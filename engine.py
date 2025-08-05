# engine.py
# Project Phoenix's Core Engine (Version 2.8 - Corrected Imports)

import time, random, re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options # <-- YEH LINE MISSING THI, AB WAPAS DAAL DI GAYI HAI.
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, ElementClickInterceptedException, TimeoutException
from bs4 import BeautifulSoup
import config, database_manager
from reporter import create_excel_report

def clean_price(price_text):
    if price_text is None: return 0.0
    cleaned_text = re.sub(r'[^\d.]', '', price_text)
    try: return float(cleaned_text)
    except (ValueError, TypeError): return 0.0

def clean_rating_count(rating_text):
    if rating_text is None: return 0
    cleaned_text = re.sub(r'\D', '', rating_text)
    try: return int(cleaned_text)
    except (ValueError, TypeError): return 0

def scrape_website(website_key, search_query):
    print(f"\n{'='*20}\n[ENGINE] Starting scrape for '{search_query}' on '{website_key}'\n{'='*20}")
    
    site_config = config.CONFIG.get(website_key)
    if not site_config:
        print(f"[ENGINE ERROR] No configuration found for website: {website_key}")
        return

    chrome_options = Options()
    chrome_options.add_argument(f"user-agent={config.HEADERS['User-Agent']}")
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")
    
    driver = None
    try:
        driver = webdriver.Chrome(options=chrome_options)
        search_url = f"{site_config['search_url']}{search_query}"
        driver.get(search_url)

        pages_to_scrape = site_config['rules']['pages_to_scrape']
        
        for page_num in range(1, pages_to_scrape + 1):
            print(f"\n{'*'*10} Scraping Page: {page_num} {'*'*10}")
            
            if page_num == 1:
                print("[ENGINE] Performing initial deep scroll for lazy loading...")
                last_height = driver.execute_script("return document.body.scrollHeight")
                patience_counter = 0
                while patience_counter < 3:
                    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                    time.sleep(random.uniform(2, 4))
                    new_height = driver.execute_script("return document.body.scrollHeight")
                    if new_height == last_height: patience_counter += 1
                    else: patience_counter = 0
                    last_height = new_height
                print("[ENGINE] Initial scroll complete.")

            try:
                print("[ENGINE] Intelligently waiting for product cards to appear...")
                WebDriverWait(driver, 30).until(
                    EC.presence_of_all_elements_located((By.CSS_SELECTOR, site_config['product_card']))
                )
                print("[ENGINE] Product cards are visible. Proceeding to scrape.")
            except TimeoutException:
                print("[ENGINE] Waited for 30 seconds, but no products were found. Assuming end of results.")
                break

            soup = BeautifulSoup(driver.page_source, 'html.parser')
            product_cards = soup.select(site_config['product_card'])
            print(f"[ENGINE] Found {len(product_cards)} products on page {page_num}. Processing...")
            
            if not product_cards:
                print("[ENGINE] No products found on this page after waiting. Stopping.")
                break

            for card in product_cards:
                try:
                    title_element = card.select_one(site_config['title'])
                    title = title_element.get_text(strip=True) if title_element else None
                    if not title: continue
                    keywords = site_config['rules']['filter_keywords']
                    if keywords and not any(keyword.lower() in title.lower() for keyword in keywords): continue

                    price_element = card.select_one(site_config['price'])
                    price_text = price_element.get_text(strip=True) if price_element else None
                    seller = card.select_one(site_config.get('seller', '')).get_text(strip=True) if site_config.get('seller') and card.select_one(site_config.get('seller')) else 'N/A'
                    stock_info = card.select_one(site_config.get('stock_info', '')).get_text(strip=True) if site_config.get('stock_info') and card.select_one(site_config.get('stock_info')) else 'N/A'
                    rating_count = card.select_one(site_config.get('rating_count', '')).get_text(strip=True) if site_config.get('rating_count') and card.select_one(site_config.get('rating_count')) else None

                    product_data = {'website': website_key, 'title': title, 'price': clean_price(price_text),'seller': seller, 'stock_info': stock_info, 'rating_count': clean_rating_count(rating_count)}
                    database_manager.save_product_data(product_data)
                except Exception as e:
                    print(f"[ENGINE WARNING] Could not process a card on page {page_num}. Error: {e}")
            
            if page_num >= pages_to_scrape:
                print("\n[ENGINE] Reached the target number of pages to scrape.")
                break
            
            try:
                print("\n[ENGINE] Looking for 'Next Page' button...")
                next_page_button = driver.find_element(By.CSS_SELECTOR, site_config['next_page_selector'])
                if 'disabled' in next_page_button.get_attribute('class') or next_page_button.get_attribute('aria-disabled') == 'true':
                    print("[ENGINE] 'Next Page' button is disabled. Reached the last available page.")
                    break

                driver.execute_script("arguments[0].click();", next_page_button)

                page_load_delay = random.uniform(3, 6)
                print(f"[ENGINE] Navigating to page {page_num + 1}... waiting for {page_load_delay:.2f} seconds.")
                time.sleep(page_load_delay)

            except NoSuchElementException:
                print("[ENGINE] Could not find 'Next Page' button. Assuming it's the last page.")
                break
            except Exception as e:
                print(f"[ENGINE ERROR] An unexpected error occurred while trying to go to the next page: {e}")
                break

    except Exception as e:
        print(f"[ENGINE FATAL ERROR] An error occurred during the scraping process for {website_key}: {e}")
    finally:
        if driver:
            driver.quit()
        inter_website_delay = random.uniform(5, 10)
        print(f"\n[ENGINE] Finished with {website_key}. Waiting for {inter_website_delay:.2f} seconds before the next task...")
        time.sleep(inter_website_delay)


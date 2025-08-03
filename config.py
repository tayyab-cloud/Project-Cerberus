# config.py
# Project Phoenix Control Panel
# This file contains all configurations, rules, and selectors for the scraper.

# --- Global Settings ---

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36',
    'Accept-Language': 'en-US,en;q=0.9',
    'Accept-Encoding': 'gzip, deflate, br',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
    'Connection': 'keep-alive',
}

# --- Website-Specific Configurations ---

CONFIG = {
    'daraz': {
        'search_url': 'https://www.daraz.pk/catalog/?q=',
        'next_page_selector': 'li.ant-pagination-next', # <-- CONFIRMED SELECTOR
        
        # --- CSS Selectors ---
        'product_card': 'div[data-qa-locator="product-item"]',
        'title': 'div.RfADt > a',
        'price': 'span.ooOxS',
        'seller': 'span.oa6ri',
        'stock_info': 'span._1cEkb',
        'rating_count': 'span.qzqFw',

        # --- Scraping & Data Rules ---
        'rules': {
            'delay_range_seconds': (1, 7),
            'pages_to_scrape': 5, # Hum 5 pages scrape karenge
            'filter_keywords': ['laptop', 'notebook', 'macbook', 'probook', 'ideapad']
        }
    },
    
    'ishopping': {
        'search_url': 'https://www.ishopping.pk/catalogsearch/result/?q=',
        'next_page_selector': 'a.action.next', # <-- CONFIRMED SELECTOR
        
        # --- CSS Selectors ---
        'product_card': 'div.product-item-info',
        'title': 'a.product-item-link',
        'price': 'span[id^="product-price-"] span.price',
        'seller': '',
        'stock_info': 'span.ddnone',
        'rating_count': '',

        # --- Scraping & Data Rules ---
        'rules': {
            'delay_range_seconds': (2, 8),
            'pages_to_scrape': 5, # Hum 5 pages scrape karenge
            'filter_keywords': ['laptop', 'notebook', 'macbook', 'ideapad', 'pavilion', 'vivobook']
        }
    }
}
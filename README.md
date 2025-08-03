# Project Phoenix: Competitor Price Monitoring Engine

A flexible and robust web scraping engine designed to monitor product prices, stock availability, and ratings from e-commerce websites like Daraz.pk and iShopping.pk. The project is built from scratch, emphasizing a clean, scalable architecture and ethical scraping practices.

## Goal
The primary objective of this project is to create a reliable tool that businesses can use to track competitor pricing strategies. The system is designed to be easily configurable, allowing the addition of new websites and data points with minimal code changes.

## Core Features
- **Multi-Website Support:** Easily extendable to new websites by adding configurations to `config.py`.
- **Dynamic Content Handling:** Utilizes `Selenium` to effectively scrape modern, JavaScript-heavy websites.
- **Human-like Scraping Behavior:** Implements several techniques to avoid detection and IP bans:
  - **Smooth Scrolling:** Mimics human scrolling behavior to properly trigger lazy-loaded content.
  - **Patient Loading:** Intelligently waits at the bottom of the page to ensure all dynamic elements have loaded.
  - **Randomized Delays:** Applies random waiting times between requests to avoid creating a detectable pattern.
- **Intelligent Data Filtering:** Saves only relevant products by filtering titles based on predefined keywords (e.g., 'laptop', 'macbook').
- **Robust Error Handling:** Gracefully handles missing data points or elements, preventing the scraper from crashing.
- **Persistent Data Storage:** Stores all scraped data in a structured `SQLite` database for reliability and future analysis.
- **Automated Reporting:** Generates a clean, timestamped Excel report from the scraped data with a single command.

## Project Architecture
The project follows the "Separation of Concerns" principle, dividing the application into four distinct modules:
- **`config.py` (The Control Panel):** Contains all site-specific configurations, including URLs, CSS selectors, and scraping rules.
- **`database_manager.py` (The Record Keeper):** Manages all database interactions, including table creation and data insertion.
- **`engine.py` (The Core Scraper):** The heart of the project, responsible for performing the actual web scraping tasks.
- **`reporter.py` (The Analyst):** Fetches data from the database and generates the final Excel report using `pandas`.
- **`main.py` (The Orchestrator):** The single entry point that runs the entire scraping and reporting pipeline in the correct order.

## How to Run
Follow these steps to set up and run the project locally.

1.  **Clone the Repository:**
    ```bash
    git clone https://github.com/your-username/Project-Phoenix-Scraper.git
    cd Project-Phoenix-Scraper
    ```
    *(Note: Replace `your-username` with your actual GitHub username.)*

2.  **Create and Activate a Virtual Environment:**
    ```bash
    # For Windows
    python -m venv venv
    venv\Scripts\activate

    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies:**
    A `requirements.txt` file is included for easy installation.
    ```bash
    pip install -r requirements.txt
    ```
    *(If `requirements.txt` is not present, you can install the packages manually: `pip install selenium beautifulsoup4 pandas openpyxl`)*

4.  **Run the Project:**
    Execute the main script to start the entire process.
    ```bash
    python main.py
    ```
The application will first scrape the data from the configured websites and then automatically generate a `Price_Report_YYYY-MM-DD_HH-MM-SS.xlsx` file in the project directory upon completion.
# main.py
# The orchestrator for Project Phoenix.
# This is the single entry point to run the entire application.
# It calls the engine to scrape the data and then calls the reporter to generate the Excel file.

# --- Import necessary modules ---
# We are not just importing them, we are importing the functions we need from them.
from engine import scrape_website
from database_manager import create_database_and_table
from reporter import create_excel_report
import config # We need the config to loop through the websites

def run_project():
    """
    The main function that orchestrates the entire project workflow.
    """
    print("==================================================")
    print("======      PROJECT PHOENIX: STARTING     ======")
    print("==================================================")

    # --- STAGE 1: SETUP ---
    # Prepare the database and table before starting anything.
    print("\n--- STAGE 1: Initializing Database ---")
    create_database_and_table()
    
    # --- STAGE 2: SCRAPING ---
    # Loop through each website defined in the config file and scrape it.
    print("\n--- STAGE 2: Starting Scraping Engine ---")
    search_term = "laptop"  # You can change this to any product you want to search
    
    # Check if there are any websites to scrape
    if not config.CONFIG:
        print("[MAIN] No websites found in config.py. Exiting.")
        return
        
    for site in config.CONFIG:
        scrape_website(site, search_term)
        
    print("\n--- All scraping tasks are complete. ---")

    # --- STAGE 3: REPORTING ---
    # Once all scraping is done, generate the final report.
    print("\n--- STAGE 3: Generating Excel Report ---")
    create_excel_report()
    
    print("\n==================================================")
    print("====== PROJECT PHOENIX: ALL TASKS FINISHED ======")
    print("==================================================")

# --- This is the official starting point of the application ---
if __name__ == '__main__':
    run_project()
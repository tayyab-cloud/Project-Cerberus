# database_manager.py
# Project Phoenix's Record Keeper
# This module handles all interactions with the SQLite database.
# Its responsibilities are to create the database and table, and to save scraped data.

import sqlite3
from sqlite3 import Error
from datetime import datetime

# --- Constants ---
DATABASE_NAME = "product_data.db"

def create_database_and_table():
    """
    Connects to the SQLite database (creates it if it doesn't exist)
    and creates the 'products' table if it's not already there.
    This function should be called once when the main script starts.
    """
    conn = None
    try:
        # Connect to the database file
        conn = sqlite3.connect(DATABASE_NAME)
        cursor = conn.cursor()
        print(f"[DB] Successfully connected to {DATABASE_NAME}")

        # --- SQL statement to create the products table ---
        # We use "IF NOT EXISTS" to prevent errors if the table is already there.
        # The table schema matches all the data points we decided to scrape.
        create_table_query = """
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            website TEXT NOT NULL,
            product_title TEXT NOT NULL,
            price REAL NOT NULL,
            seller TEXT,
            stock_info TEXT,
            rating_count INTEGER
        );
        """
        
        cursor.execute(create_table_query)
        conn.commit()
        print("[DB] Table 'products' is ready.")

    except Error as e:
        print(f"[DB ERROR] An error occurred: {e}")
    finally:
        # Always close the connection
        if conn:
            conn.close()
            print("[DB] Connection closed.")

def save_product_data(product_data):
    """
    Saves a single product's data into the 'products' table.
    'product_data' is expected to be a dictionary containing the scraped info.
    """
    conn = None
    try:
        conn = sqlite3.connect(DATABASE_NAME)
        cursor = conn.cursor()

        # SQL query to insert a new row. We use placeholders (?) to prevent SQL injection.
        insert_query = """
        INSERT INTO products (timestamp, website, product_title, price, seller, stock_info, rating_count)
        VALUES (?, ?, ?, ?, ?, ?, ?);
        """
        
        # Prepare the data tuple in the correct order for the SQL query.
        # We add the current timestamp automatically.
        data_tuple = (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            product_data.get('website'),
            product_data.get('title'),
            product_data.get('price'),
            product_data.get('seller'),
            product_data.get('stock_info'),
            product_data.get('rating_count')
        )

        cursor.execute(insert_query, data_tuple)
        conn.commit()
        # print(f"[DB] Saved: {product_data.get('title')[:30]}...") # Optional: uncomment for debugging

    except Error as e:
        print(f"[DB ERROR] Failed to save data for {product_data.get('title')}: {e}")
    finally:
        if conn:
            conn.close()

# --- Main execution block for testing ---
# This code will only run if you execute this file directly (e.g., "python database_manager.py")
# It's a good way to test if the database creation works independently.
if __name__ == '__main__':
    print("Running database manager directly for setup...")
    create_database_and_table()
    print("Database setup complete.")
# reporter.py
# Project Phoenix's Analyst
# This module reads all the data from the database and generates a clean Excel report.

# --- Core Libraries ---
import sqlite3
import pandas as pd
from datetime import datetime

# --- Project-Specific Imports ---
import database_manager # We need this to get the database name

def create_excel_report():
    """
    Fetches all data from the database and saves it into a timestamped Excel file.
    """
    db_name = database_manager.DATABASE_NAME
    print(f"\n{'='*20}\n[REPORTER] Starting report generation from '{db_name}'\n{'='*20}")

    try:
        # 1. Connect to the database
        conn = sqlite3.connect(db_name)
        print("[REPORTER] Database connection successful.")

        # 2. Use pandas to read the entire 'products' table into a DataFrame
        # A DataFrame is like a powerful, in-memory spreadsheet.
        query = "SELECT * FROM products"
        df = pd.read_sql_query(query, conn)
        print(f"[REPORTER] Successfully loaded {len(df)} rows from the database.")

        # 3. Check if the DataFrame is empty
        if df.empty:
            print("[REPORTER] No data found in the database. Skipping report generation.")
            return

        # --- Data Cleaning & Formatting (Optional but Recommended) ---
        # Let's make the column headers more readable
        df.rename(columns={
            'id': 'ID',
            'timestamp': 'Timestamp',
            'website': 'Website',
            'product_title': 'Product Title',
            'price': 'Price (PKR)',
            'seller': 'Seller/Location',
            'stock_info': 'Stock Info',
            'rating_count': 'Rating Count'
        }, inplace=True)

        # 4. Generate a dynamic filename with a timestamp
        timestamp_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        report_filename = f"Price_Report_{timestamp_str}.xlsx"
        
        # 5. Save the DataFrame to an Excel file
        # `index=False` prevents pandas from writing the DataFrame index (0, 1, 2...) as a column.
        # `engine='openpyxl'` is specified for modern .xlsx format.
        df.to_excel(report_filename, index=False, engine='openpyxl')
        
        print(f"\n[SUCCESS] Report generated successfully!")
        print(f"File saved as: {report_filename}")

    except Exception as e:
        print(f"[REPORTER ERROR] An error occurred: {e}")
    finally:
        # 6. Close the connection
        if 'conn' in locals() and conn:
            conn.close()
            print("[REPORTER] Database connection closed.")

# --- Main execution block for testing ---
if __name__ == '__main__':
    # You can run this file directly after the engine has finished its job.
    create_excel_report()
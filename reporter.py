# reporter.py
# Project Phoenix's Analyst - FINAL VERSION for Project Cerberus
import sqlite3
import pandas as pd
from datetime import datetime
import os
import boto3
import database_manager

def upload_to_s3(local_file_path, bucket_name):
    # This client object is created with the correct region
    s3_client = boto3.client('s3', region_name='us-east-1')
    object_name = os.path.basename(local_file_path)
    try:
        print(f"\n[S3] Uploading report '{object_name}' to bucket '{bucket_name}'...")
        s3_client.upload_file(local_file_path, bucket_name, object_name)
        print("[S3] Upload successful!")
    except Exception as e:
        print(f"[S3 ERROR] File upload failed: {e}")

def create_excel_report():
    db_name = database_manager.DATABASE_NAME
    print(f"\n{'='*20}\n[REPORTER] Starting report generation from '{db_name}'\n{'='*20}")
    
    report_filename = None

    try:
        conn = sqlite3.connect(db_name)
        print("[REPORTER] Database connection successful.")
        query = "SELECT * FROM products"
        df = pd.read_sql_query(query, conn)
        print(f"[REPORTER] Successfully loaded {len(df)} rows from the database.")

        if df.empty:
            print("[REPORTER] No data found in the database. Skipping report generation.")
            return None

        df.rename(columns={
            'id': 'ID', 'timestamp': 'Timestamp', 'website': 'Website',
            'product_title': 'Product Title', 'price': 'Price (PKR)',
            'seller': 'Seller/Location', 'stock_info': 'Stock Info',
            'rating_count': 'Rating Count'
        }, inplace=True)

        timestamp_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        report_filename = f"Price_Report_{timestamp_str}.xlsx"
        df.to_excel(report_filename, index=False, engine='openpyxl')
        
        print(f"\n[SUCCESS] Local report generated successfully!")
        print(f"File saved as: {report_filename}")

        s3_bucket_name = "project-cerberus-reports-tayyab-123"
        upload_to_s3(local_file_path=report_filename, bucket_name=s3_bucket_name)

    except Exception as e:
        print(f"[REPORTER ERROR] An error occurred: {e}")
        report_filename = None
    finally:
        if 'conn' in locals() and conn:
            conn.close()
            print("[REPORTER] Database connection closed.")
    
    return report_filename

if __name__ == '__main__':
    create_excel_report()

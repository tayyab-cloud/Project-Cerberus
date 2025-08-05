# main.py
# PROJECT CERBERUS - The Master Orchestrator (FINAL VERSION)
# This is the single entry point to run the entire application.
# It controls the workflow and sends a final status notification.

# --- Core & AWS Libraries ---
import boto3          # <-- NEW: The AWS SDK
import traceback      # <-- NEW: To get detailed error information for emails

# --- Project-Specific Imports ---
from engine import scrape_website
from database_manager import create_database_and_table
from reporter import create_excel_report # This function must now return the filename
import config

#=======================================================
# NEW FUNCTION: Sends notification via AWS SNS
#=======================================================
def send_sns_notification(subject, message, topic_arn):
    """
    Publishes a message to a specified SNS topic.
    """
    try:
        print(f"\n[SNS] Sending notification: '{subject}'")
        sns_client = boto3.client('sns', region_name='us-east-1')
        response = sns_client.publish(
            TopicArn=topic_arn,
            Subject=subject,
            Message=message,
            MessageStructure='string' # Default, but good to be explicit
        )
        print(f"[SNS] Notification sent successfully! Message ID: {response['MessageId']}")
    except Exception as e:
        print(f"[SNS ERROR] Failed to send notification: {e}")

#=======================================================
# Main Execution Block - Now with Notification Logic
#=======================================================
if __name__ == '__main__':
    
    # --- CONFIGURATION: Your SNS Topic ARN ---
    SNS_TOPIC_ARN = "arn:aws:sns:us-east-1:495599745008:Project-Cerberus-Notifications" # <-- Aapka ARN yahan hai

    # Initialize variables for the final email message
    email_subject = ""
    email_body = ""

    print("==================================================")
    print("======      PROJECT CERBERUS: STARTING      ======")
    print("==================================================")

    try:
        # --- STAGE 1: SETUP ---
        print("\n--- STAGE 1: Initializing Database ---")
        create_database_and_table()
        
        # --- STAGE 2: SCRAPING ---
        print("\n--- STAGE 2: Starting Scraping Engine ---")
        search_term = "laptop"
        
        if not config.CONFIG:
            print("[MAIN] No websites found in config.py. Exiting.")
        else:
            for site in config.CONFIG:
                scrape_website(site, search_term)
        
        print("\n--- All scraping tasks are complete. ---")

        # --- STAGE 3: REPORTING ---
        print("\n--- STAGE 3: Generating Excel Report ---")
        # The updated reporter function returns the filename or None
        generated_report_name = create_excel_report()
        
        # --- Prepare notification message based on the outcome ---
        if generated_report_name:
            email_subject = "✅ SUCCESS: Project Cerberus Scraping Complete"
            email_body = f"""
Hello,

The automated scraper has successfully completed its run.

Report Name: {generated_report_name}
The report has been uploaded to your S3 bucket.

This is an automated message from Project Cerberus.
"""
        else:
            email_subject = "⚠️ WARNING: Project Cerberus ran but generated NO report"
            email_body = f"""
Hello,

The automated scraper completed its run, but no new report was generated.
This could be because no products were found, or an error occurred during the reporting stage.

Please check the 'cron.log' file on the EC2 server for details.

This is an automated message from Project Cerberus.
"""

    except Exception as e:
        # If any part of the script fails unexpectedly, this block will run
        print(f"\n[FATAL ERROR] The script crashed unexpectedly!")
        
        email_subject = "❌ CRITICAL FAILURE: Project Cerberus Script Crashed"
        email_body = f"""
Hello,

The main Project Cerberus script has crashed due to a critical error.
The process did not complete successfully.

Please login to the EC2 server and check the logs immediately.

Error Details:
{traceback.format_exc()}
"""

    finally:
        # --- FINAL STAGE: NOTIFICATION ---
        # This `finally` block ensures that a notification is ALWAYS sent,
        # whether the script succeeded, failed gracefully, or crashed.
        if email_subject and email_body: # Make sure we have a message to send
            send_sns_notification(email_subject, email_body, SNS_TOPIC_ARN)

        print("\n==============================================")
        print("====== PROJECT CERBERUS: RUN FINISHED ======")
        print("==============================================")

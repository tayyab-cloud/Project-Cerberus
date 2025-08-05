# Project Cerberus: End-to-End Automated Web Scraping Pipeline

This project demonstrates a fully automated, cloud-based web scraping application built on AWS. It automatically scrapes product data, generates a report, saves it to cloud storage, and sends a success/failure notification via email.

## Key Features
- **Automated Scheduling:** Runs daily without any manual intervention using Cron.
- **Cloud-Native:** Deployed entirely on AWS Free Tier services.
- **Robust Scraping:** Uses Selenium with intelligent waits to handle dynamic web pages and anti-bot measures.
- **Persistent Storage:** Saves final reports securely in an Amazon S3 bucket.
- **Proactive Notifications:** Uses Amazon SNS to send email alerts on job completion status.
- **Secure by Design:** Leverages IAM Roles for AWS service permissions instead of hard-coded keys.

## Technology Stack
- **Cloud:** AWS (EC2, S3, IAM, SNS)
- **Language:** Python
- **Core Libraries:**
    - `Selenium`: For web browser automation and scraping.
    - `Pandas`: For data manipulation and Excel report generation.
    - `Boto3`: AWS SDK for Python to interact with S3 and SNS.
- **Automation:** Linux Cron Job
- **Database:** SQLite

## How It Works
1. A Cron job on an EC2 instance triggers the main Python script.
2. The script scrapes product data from multiple websites.
3. The data is temporarily stored in an SQLite database.
4. A Pandas DataFrame is used to generate a timestamped Excel report.
5. The report is uploaded to a private S3 bucket using Boto3.
6. Finally, an email notification is sent via SNS, indicating the outcome of the run.

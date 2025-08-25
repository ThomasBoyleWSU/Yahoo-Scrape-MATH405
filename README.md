# Historical Stock Data Fetcher
A simple Python script that fetches historical stock market data and exports it to a CSV file. Built to solve a real-world problem encountered during a university Financial Mathematics course.

# Overview
During my Financial Mathematics course (MATH 405), the class needed easy access to historical equity data for analysis. The recommended platforms required paid subscriptions for data export. Instead of manual data entry or seeking out free alternatives, I developed this automated solution using the yfinance library.

This project demonstrates practical problem-solving skills by automating a tedious task, and it was successfully shared with and used by other students in the course.

# Features
* Fetches Historical Data: Retrieves Open, High, Low, Close, and Volume for any valid ticker symbol.
* Flexible Timeframes: Allows users to specify a start date and data interval (e.g., 3d, 2mo, 1y).
* Simple Interface: Guides the user with input prompts.
* CSV Export: Automatically saves the cleaned data to a CSV file named (TICKER)_historical_data.csv.

# Usage
Requires python and yfinance to be installed.

Run the script and follow the prompts:

Enter the ticker symbol (e.g., SPY, MSFT, AMZN).

Enter the desired interval (e.g., 1d for daily, 1mo for monthly, 1y for yearly).

Enter the start date in YYYY-MM-DD format.

# Technologies Used
* Python: Core programming language.
* yfinance: A popular and reliable library to download market data from Yahoo Finance.

# Skills Demonstrated
* API Integration
* Web Scraping
* Practical Problem Solving With Automation
* Peer Collaboration & Support

# Sales Summary Generator (Python)

A Python script that processes multiple CSV sales files and generates a consolidated Excel report with revenue summaries.

The script reads all CSV files in a specified folder, calculates revenue per record, groups data by branch, and exports the results into a multi-sheet Excel file.

## Features
- Reads multiple CSV files from a folder
- Calculates revenue using quantity and unit price
- Automatically extracts branch names from filenames
- Generates a combined dataset and revenue summary
- Exports results to a single Excel file with multiple sheets

## Output
The script generates an Excel file named:
sales_summary.xlsx


### Sheets included:
- **Combined_Data** – All sales records from all CSV files
- **Summary** – Total revenue per branch and grand total

## Requirements
- Python 3.x

## Installation
Clone the repository:
```bash
git clone https://github.com/your-username/sales-summary-generator.git
cd sales-summary-generator
Install dependencies:

pip install -r requirements.txt

Usage

Run the script using Python:

python generate_sales_summary.py


When prompted, enter the folder containing CSV sales files:

Enter the folder location: C:\Users\YourName\Sales_Data

CSV File Format

Each CSV file should contain the following columns:

Quantity

Unit price

The branch name is automatically extracted from the filename.
Example filename:

london_sales.csv


→ Branch name: london

Example

Input files:

london_sales.csv
paris_sales.csv
newyork_sales.csv


Output:

sales_summary.xlsx
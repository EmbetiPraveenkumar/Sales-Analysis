# Sales Analysis System

A complete data analysis project designed to analyze sales data using SQL, Pandas, and NumPy as outlined in the Product Requirements Document.

## Project Structure

```text
casestudy-SPN/
│
├── sql/
│   ├── schema_and_data.sql   # SQL queries to create the DB, tables, and insert records
│   └── analysis_queries.sql  # SQL queries for analysis (Revenue, Top Products, etc.)
│
├── src/
│   └── analysis.py           # Python script for Pandas, NumPy, and Matplotlib logic
│
├── requirements.txt          # Python dependencies
└── README.md                 # Project instructions
```

## Setup & Execution Guide

### 1. Database Setup
Ensure you have MySQL installed and running on your machine.
1. Open your MySQL client (e.g., MySQL Workbench, Command Line).
2. Run the code inside `sql/schema_and_data.sql` to generate the `sales_analysis` database.

### 2. Python Environment Setup
Install the necessary Python libraries using the `requirements.txt` file.

```bash
# Open terminal in the project directory and run:
pip install -r requirements.txt
```

### 3. Database Connection Configuration
Before running the Python script, update the database connection credentials.
1. Open `src/analysis.py`.
2. In the `get_db_connection()` function, change the `password='your_password'` field to match your actual MySQL `root` password.

### 4. Running the Analysis
Run the main analysis script from your terminal:

```bash
python src/analysis.py
```

This will execute the Pandas data aggregations against your SQL database, print out the NumPy array analysis, and display a Matplotlib line chart for monthly sales.

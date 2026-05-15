import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import mysql.connector
import warnings

# Suppress pandas warning about raw db connection
warnings.filterwarnings('ignore', category=UserWarning)

def get_db_connection():
    """Establish and return a connection to the MySQL database."""
    # NOTE: Replace 'your_password' with your actual MySQL root password
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='Praveen@2004',
        database='sales_analysis'
    )

def fetch_data():
    """Fetch and display analytical data using Pandas and SQL."""
    print("Connecting to the database...")
    conn = get_db_connection()
    print("Connected successfully!\n")
    
    # 1. Total Sales Revenue
    query1 = """
    SELECT 
        SUM(p.price * s.quantity) AS total_revenue
    FROM sales s
    JOIN products p ON s.product_id = p.product_id;
    """
    revenue_df = pd.read_sql(query1, conn)
    print("--- Total Revenue ---")
    print(revenue_df)
    print("\n")
    
    # 2. Top Selling Products
    query2 = """
    SELECT 
        p.product_name,
        SUM(s.quantity) AS total_quantity
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY p.product_name
    ORDER BY total_quantity DESC;
    """
    top_products_df = pd.read_sql(query2, conn)
    print("--- Top Selling Products ---")
    print(top_products_df)
    print("\n")
    
    # 3. Monthly Sales Report
    query3 = """
    SELECT 
        MONTH(sale_date) AS month,
        SUM(quantity) AS total_sales
    FROM sales s
    GROUP BY month;
    """
    monthly_sales_df = pd.read_sql(query3, conn)
    print("--- Monthly Sales Report ---")
    print(monthly_sales_df)
    print("\n")
    
    # 4. Region-wise Revenue
    query4 = """
    SELECT 
        s.region,
        SUM(p.price * s.quantity) AS revenue
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY s.region;
    """
    region_revenue_df = pd.read_sql(query4, conn)
    print("--- Region-wise Revenue ---")
    print(region_revenue_df)
    print("\n")
    
    conn.close()

def numpy_analysis():
    """Perform numerical operations using NumPy."""
    print("--- NumPy Array Analysis ---")
    sales = np.array([10000, 20000, 15000, 30000])

    print(f"Sales Array: {sales}")
    print(f"Average Sales: {np.mean(sales)}")
    print(f"Maximum Sales: {np.max(sales)}")
    print(f"Minimum Sales: {np.min(sales)}")
    print("\n")

def visualize_data():
    """Visualize sample sales data using Matplotlib."""
    print("--- Generating Visualization ---")
    monthly_sales = [10000, 20000, 15000]
    months = ['Jan', 'Feb', 'Mar']

    plt.figure(figsize=(8, 5))
    plt.plot(months, monthly_sales, marker='o', linestyle='-', color='#1f77b4', linewidth=2)
    plt.title("Monthly Sales Trend", fontsize=14)
    plt.xlabel("Months", fontsize=12)
    plt.ylabel("Sales ($)", fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.7)
    
    print("Close the visualization window to complete the script.")
    plt.show()

if __name__ == "__main__":
    print("====================================")
    print("    SALES ANALYSIS SYSTEM START     ")
    print("====================================\n")
    
    # Database operations (Wrapped in try-except in case DB isn't setup)
    try:
        fetch_data()
    except Exception as e:
        print(f"Could not connect to database or fetch data.")
        print(f"Error: {e}")
        print("Please ensure MySQL is running, the database 'sales_analysis' is created, and your credentials in get_db_connection() are correct.\n")
    
    # NumPy calculations
    numpy_analysis()
    
    # Matplotlib visualizations
    visualize_data()
    
    print("Analysis complete.")

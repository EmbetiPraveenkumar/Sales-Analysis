import mysql.connector
import os

def setup_database():
    print("Connecting to MySQL server...")
    # Connect without specifying the database so we can create it
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Praveen@2004'
    )
    cursor = conn.cursor()
    
    print("Creating database, tables, and inserting sample data...")
    
    # Path to the SQL file
    sql_file_path = os.path.join(os.path.dirname(__file__), '..', 'sql', 'schema_and_data.sql')
    
    with open(sql_file_path, 'r') as file:
        sql_script = file.read()
        
    # Split the script by semicolon and execute each statement
    statements = sql_script.split(';')
    for statement in statements:
        if statement.strip():
            print(f"Executing: {statement[:50].strip()}...")
            cursor.execute(statement)
            
    conn.commit()
    cursor.close()
    conn.close()
    print("Database setup complete! 'sales_analysis' database has been created and populated.")

if __name__ == "__main__":
    try:
        setup_database()
    except Exception as e:
        print(f"Error setting up database: {e}")

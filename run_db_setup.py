import os
from database.connection import get_connection

def run_sql_script(filename):
    print(f"Running {filename}...")
    with open(filename, 'r', encoding='utf-8') as f:
        sql = f.read()
    
    conn = get_connection()
    try:
        # execute_string executes a multi-statement string on Snowflake
        cursors = conn.execute_string(sql)
        for cur in cursors:
            print(f"Executed statement: {cur.description or 'No desc'}")
            cur.close()
        print(f"Successfully finished {filename}\n")
    except Exception as e:
        print(f"Error executing {filename}: {e}\n")
    finally:
        conn.close()

if __name__ == "__main__":
    run_sql_script("sql/create_tables.sql")
    run_sql_script("sql/procedures.sql")
    run_sql_script("sql/sample_data.sql")

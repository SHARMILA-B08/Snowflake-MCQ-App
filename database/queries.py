from database.connection import get_connection

# Execute INSERT, UPDATE, DELETE
def execute_query(query, params=None):
    conn = get_connection()
    cur = conn.cursor()

    if params:
        cur.execute(query, params)
    else:
        cur.execute(query)

    conn.commit()
    cur.close()
    conn.close()

# Execute SELECT
def fetch_query(query, params=None):
    conn = get_connection()
    cur = conn.cursor()

    if params:
        cur.execute(query, params)
    else:
        cur.execute(query)

    data = cur.fetchall()

    cur.close()
    conn.close()

    return data
from database.connection import get_connection
from utils.hashing import verify_password


# ==========================================
# AUTHENTICATE USER
# ==========================================

def authenticate_user(email, password):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
        SELECT
            USER_ID,
            NAME,
            EMAIL,
            PASSWORD,
            ROLE
        FROM USERS
        WHERE EMAIL=%s
        """, (email,))

        user = cur.fetchone()

        if user is None:
            return None

        stored_password = user[3]

        if verify_password(password, stored_password):

            return {
                "USER_ID": user[0],
                "NAME": user[1],
                "EMAIL": user[2],
                "ROLE": user[4]
            }

        return None

    except Exception as e:

        print(e)
        return None

    finally:

        cur.close()
        conn.close()
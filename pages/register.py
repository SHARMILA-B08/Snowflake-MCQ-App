import streamlit as st
from database.connection import get_connection
from utils.hashing import hash_password
from utils.css_loader import load_css

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Register",
    page_icon="📝",
    layout="centered"
)

load_css()

# =====================================================
# HEADER
# =====================================================

st.title("📝 User Registration")
st.markdown("Create a new account")
st.markdown("---")

# =====================================================
# FORM
# =====================================================

with st.form("register_form"):

    name = st.text_input("Full Name")

    email = st.text_input("Email Address")

    password = st.text_input(
        "Password",
        type="password"
    )

    role = st.selectbox(
        "Role",
        ["Student", "Teacher"]
    )

    submit = st.form_submit_button("Register")

# =====================================================
# REGISTER
# =====================================================

if submit:

    if name == "" or email == "" or password == "":

        st.warning("Please fill all fields.")

    else:

        conn = get_connection()
        cur = conn.cursor()

        try:

            cur.execute("""
            SELECT COUNT(*)
            FROM USERS
            WHERE EMAIL=%s
            """,(email,))

            exists = cur.fetchone()[0]

            if exists > 0:

                st.error("Email already exists.")

            else:

                encrypted_password = hash_password(password)

                cur.execute("""
                INSERT INTO USERS
                (
                    NAME,
                    EMAIL,
                    PASSWORD,
                    ROLE
                )
                VALUES
                (
                    %s,%s,%s,%s
                )
                """,
                (
                    name,
                    email,
                    encrypted_password,
                    role
                ))

                conn.commit()

                st.success("✅ Registration Successful")

                if st.button("Go to Login"):

                    st.switch_page("app.py")

        except Exception as e:

            st.error(e)

        finally:

            cur.close()
            conn.close()

# =====================================================
# BACK
# =====================================================

st.markdown("---")

if st.button("⬅ Back to Login"):

    st.switch_page("app.py")
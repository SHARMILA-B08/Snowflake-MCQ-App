import streamlit as st
from database.connection import get_connection
from utils.auth import hash_password
from utils.css_loader import load_css

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Forgot Password",
    page_icon="🔑",
    layout="centered"
)

load_css()

# ==================================================
# TITLE
# ==================================================

st.title("🔑 Reset Password")
st.markdown("---")

# ==================================================
# INPUT FIELDS
# ==================================================

email = st.text_input(
    "Registered Email"
)

new_password = st.text_input(
    "New Password",
    type="password"
)

confirm_password = st.text_input(
    "Confirm Password",
    type="password"
)

# ==================================================
# RESET PASSWORD
# ==================================================

if st.button(
    "Reset Password",
    use_container_width=True
):

    # Validation

    if email == "" or new_password == "" or confirm_password == "":

        st.warning(
            "Please fill all fields."
        )

    elif new_password != confirm_password:

        st.error(
            "Passwords do not match."
        )

    else:

        try:

            conn = get_connection()
            cur = conn.cursor()

            # Check Email

            cur.execute("""
            SELECT USER_ID
            FROM USERS
            WHERE EMAIL=%s
            """,
            (email,)
            )

            user = cur.fetchone()

            if user:

                hashed_password = hash_password(
                    new_password
                )

                cur.execute("""
                UPDATE USERS
                SET PASSWORD=%s
                WHERE EMAIL=%s
                """,
                (
                    hashed_password,
                    email
                ))

                conn.commit()

                st.success(
                    "✅ Password Reset Successfully!"
                )

                st.info(
                    "You can now login using your new password."
                )

            else:

                st.error(
                    "❌ Email not found."
                )

            cur.close()
            conn.close()

        except Exception as e:

            st.error(
                f"Error : {e}"
            )

# ==================================================
# BACK TO LOGIN
# ==================================================

st.markdown("---")

if st.button(
    "⬅ Back to Login",
    use_container_width=True
):

    st.switch_page(
        "app.py"
    )
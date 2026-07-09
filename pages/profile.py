import streamlit as st
from database.connection import get_connection
from utils.css_loader import load_css


# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Profile",
    page_icon="👤",
    layout="wide"
)

load_css()


# ==================================================
# LOGIN CHECK
# ==================================================

if "logged_in" not in st.session_state or not st.session_state.logged_in:

    st.warning("Please login first.")

    st.switch_page("app.py")


# ==================================================
# DATABASE
# ==================================================

conn = get_connection()
cur = conn.cursor()


# ==================================================
# TITLE
# ==================================================

st.title("👤 My Profile")

st.markdown("---")


# ==================================================
# GET USER DETAILS
# ==================================================

cur.execute("""
SELECT
USER_ID,
NAME,
EMAIL,
ROLE,
CREATED_AT

FROM USERS

WHERE USER_ID=%s
""",
(
    st.session_state.user_id,
))

user = cur.fetchone()



if user:


    col1, col2 = st.columns(2)


    with col1:

        st.info(
            f"""
            ### 👤 User Information

            **User ID:** {user[0]}

            **Name:** {user[1]}

            **Email:** {user[2]}

            **Role:** {user[3]}
            """
        )


    with col2:

        st.success(
            f"""
            ### 📅 Account Details

            **Account Created:**

            {user[4]}

            **Status:**

            Active

            """
        )


else:

    st.error(
        "User profile not found."
    )



# ==================================================
# BACK BUTTON
# ==================================================

st.markdown("---")


if st.button(
    "⬅ Back Dashboard",
    use_container_width=True
):

    if st.session_state.role == "Teacher":

        st.switch_page(
            "pages/teacher_dashboard.py"
        )

    else:

        st.switch_page(
            "pages/student_dashboard.py"
        )


cur.close()
conn.close()
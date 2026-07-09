import streamlit as st
from database.connection import get_connection
from utils.auth import verify_password

st.set_page_config(page_title="Login")

st.title("🔐 Login")

email = st.text_input("Email")

password = st.text_input(
    "Password",
    type="password"
)

if st.button("Login"):

    try:

        conn = get_connection()

        cur = conn.cursor()

        cur.execute("""
        SELECT USER_ID,
               NAME,
               PASSWORD,
               ROLE
        FROM USERS
        WHERE EMAIL=%s
        """,(email,))

        user = cur.fetchone()

        if user:

            if verify_password(password,user[2]):

                st.session_state["user_id"]=user[0]
                st.session_state["name"]=user[1]
                st.session_state["role"]=user[3]

                st.success("Login Successful")

                if user[3]=="Teacher":

                    st.switch_page(
                        "pages/teacher_dashboard.py"
                    )

                else:

                    st.switch_page(
                        "pages/student_dashboard.py"
                    )

            else:

                st.error("Incorrect Password")

        else:

            st.error("User Not Found")

        cur.close()
        conn.close()

    except Exception as e:

        st.error(e)
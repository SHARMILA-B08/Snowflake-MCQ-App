import streamlit as st
from datetime import datetime


# ==============================
# PAGE TITLE
# ==============================

def page_title(title, icon="🎓"):

    st.markdown(
        f"""
        <h1 style='text-align:center;
        color:#1E3A8A;'>
        {icon} {title}
        </h1>
        """,
        unsafe_allow_html=True
    )


# ==============================
# PAGE HEADER
# ==============================

def page_header(title, subtitle=""):

    st.markdown(
        f"""
        <div style="

        background:linear-gradient(90deg,#1565C0,#42A5F5);

        padding:20px;

        border-radius:15px;

        text-align:center;

        color:white;

        margin-bottom:20px;

        box-shadow:0px 4px 10px rgba(0,0,0,.2);

        ">

        <h2>{title}</h2>

        <p>{subtitle}</p>

        </div>
        """,

        unsafe_allow_html=True
    )


# ==============================
# FOOTER
# ==============================

def footer():

    st.markdown("---")

    st.markdown(

        f"""
        <center>

        <small>

        © {datetime.now().year}

        Snowflake MCQ Examination System

        </small>

        </center>
        """,

        unsafe_allow_html=True
    )


# ==============================
# SUCCESS MESSAGE
# ==============================

def success(message):

    st.success(message)


# ==============================
# ERROR MESSAGE
# ==============================

def error(message):

    st.error(message)


# ==============================
# WARNING MESSAGE
# ==============================

def warning(message):

    st.warning(message)


# ==============================
# INFO MESSAGE
# ==============================

def info(message):

    st.info(message)


# ==============================
# DIVIDER
# ==============================

def divider():

    st.markdown("---")


# ==============================
# LOGOUT BUTTON
# ==============================

def logout_button():

    if st.button("🚪 Logout", use_container_width=True):

        st.session_state.clear()

        st.switch_page("app.py")
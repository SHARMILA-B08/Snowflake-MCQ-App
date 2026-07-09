import streamlit as st
from database.connection import get_connection
from utils.css_loader import load_css
from utils.session import logout

st.set_page_config(
    page_title="Manage Students",
    page_icon="👨‍🎓",
    layout="wide"
)

load_css()

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first.")
    st.switch_page("app.py")

if st.session_state.role != "Teacher":
    st.error("Access Denied")
    st.stop()

col1, col2, col3 = st.columns([1, 1, 6])

with col1:
    if st.button("🏠 Dashboard"):
        st.switch_page("pages/teacher_dashboard.py")

with col2:
    if st.button("🚪 Logout"):
        logout()
        st.switch_page("app.py")

st.markdown("---")
import streamlit as st
from auth.login import authenticate_user
from utils.session import initialize_session, login
from utils.css_loader import load_css

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Snowflake MCQ Examination System",
    page_icon="🎓",
    layout="centered"
)

load_css()
initialize_session()

# =====================================================
# AUTO REDIRECT IF ALREADY LOGGED IN
# =====================================================

if st.session_state.logged_in:

    if st.session_state.role == "Teacher":
        st.switch_page("pages/teacher_dashboard.py")

    elif st.session_state.role == "Student":
        st.switch_page("pages/student_dashboard.py")

# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div style='
background:linear-gradient(90deg,#1565C0,#42A5F5);
padding:30px;
border-radius:15px;
text-align:center;
box-shadow:0px 6px 15px rgba(0,0,0,.25);
margin-bottom:30px;
'>
<h1 style='color:white;margin-bottom:10px;'>
🎓 Snowflake MCQ Examination System
</h1>

<h3 style='color:white;'>
Online Examination Portal
</h3>

<p style='color:white;font-size:18px;'>
Teacher & Student Login
</p>

</div>
""", unsafe_allow_html=True)

# =====================================================
# LOGIN
# =====================================================

st.subheader("🔐 Login")

email = st.text_input(
    "Email Address"
)

password = st.text_input(
    "Password",
    type="password"
)

col1, col2 = st.columns(2)

with col1:

    login_btn = st.button(
        "Login",
        use_container_width=True
    )

with col2:

    register_btn = st.button(
        "Register",
        use_container_width=True
    )

# =====================================================
# LOGIN PROCESS
# =====================================================

if login_btn:

    if email == "" or password == "":

        st.warning(
            "Please enter Email and Password."
        )

    else:

        user = authenticate_user(
            email,
            password
        )

        if user:

            login(
                user["USER_ID"],
                user["NAME"],
                user["ROLE"]
            )

            st.success(
                f"Welcome {user['NAME']}"
            )

            if user["ROLE"] == "Teacher":

                st.switch_page(
                    "pages/teacher_dashboard.py"
                )

            else:

                st.switch_page(
                    "pages/student_dashboard.py"
                )

        else:

            st.error(
                "Invalid Email or Password"
            )

# =====================================================
# REGISTER
# =====================================================

if register_btn:

    st.switch_page(
        "pages/register.py"
    )

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "© 2026 Snowflake MCQ Examination System"
)
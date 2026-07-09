import re
import streamlit as st


# ==============================
# EMAIL VALIDATION
# ==============================

def validate_email(email):

    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

    return re.match(pattern, email)


# ==============================
# PASSWORD VALIDATION
# ==============================

def validate_password(password):

    if len(password) < 6:

        return False

    return True


# ==============================
# NAME VALIDATION
# ==============================

def validate_name(name):

    return len(name.strip()) >= 3


# ==============================
# REQUIRED FIELD CHECK
# ==============================

def required_fields(*fields):

    for field in fields:

        if str(field).strip() == "":

            return False

    return True


# ==============================
# SHOW VALIDATION ERROR
# ==============================

def show_error(message):

    st.error(message)


# ==============================
# SHOW SUCCESS
# ==============================

def show_success(message):

    st.success(message)
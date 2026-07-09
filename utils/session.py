import streamlit as st

def initialize_session():

    defaults = {
        "logged_in": False,
        "user_id": None,
        "username": "",
        "role": ""
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def login(user_id, username, role):

    st.session_state.logged_in = True
    st.session_state.user_id = user_id
    st.session_state.username = username
    st.session_state.role = role


def logout():

    st.session_state.clear()
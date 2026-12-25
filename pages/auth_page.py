import streamlit as st
from database.db_manager import login_user, register_user


def render_auth_page():
    st.title("Weather Forecasting & Rain Prediction System")
    st.write("Pakistan Regional Weather Dashboard")
    st.divider()

    login_tab, signup_tab = st.tabs(["Login", "Signup"])

    with login_tab:
        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", key="login_pass")

        if st.button("Login", type="primary", use_container_width=True):
            if username == "" or password == "":
                st.error("Please enter both username and password.")
            else:
                ok, user_data = login_user(username, password)
                if ok:
                    st.session_state["logged_in"] = True
                    st.session_state["user"] = user_data
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

    with signup_tab:
        full_name = st.text_input("Full Name", key="reg_name")
        new_user = st.text_input("Username", key="reg_user")
        new_pass = st.text_input("Password", type="password", key="reg_pass")
        confirm_pass = st.text_input("Confirm Password", type="password", key="reg_confirm")

        if st.button("Signup", type="primary", use_container_width=True):
            if full_name == "" or new_user == "" or new_pass == "":
                st.error("All fields are required.")
            elif len(new_pass) < 6:
                st.error("Password must be at least 6 characters.")
            elif new_pass != confirm_pass:
                st.error("Passwords do not match.")
            else:
                ok, msg = register_user(full_name, new_user, new_pass)
                if ok:
                    st.success(msg)
                else:
                    st.error(msg)

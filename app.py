import streamlit as st
from database.db_manager import init_db
from pages.auth_page import render_auth_page
from pages.dashboard_page import render_dashboard_page

st.set_page_config(
    page_title="Weather Forecasting & Rain Prediction System",
    layout="wide",
)

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if "user" not in st.session_state:
    st.session_state["user"] = None

init_db()

if not st.session_state["logged_in"]:
    render_auth_page()
else:
    render_dashboard_page()

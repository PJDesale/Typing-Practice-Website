import streamlit as st
APP_NAME = "TypeWise"
DB_NAME = "typing_analytics_db"
def setting(section, key, default=None):
    try: return st.secrets[section][key]
    except Exception: return default

import streamlit as st

st.set_page_config(
    page_title="AI Traffic Monitoring Platform",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🚦 AI Traffic Monitoring Platform")

st.markdown("""
Welcome to the **AI Traffic Monitoring Platform**.

Use the sidebar to navigate between modules.

### Available Modules

- 🚗 Traffic Monitoring
- 🌫 Pollution Prediction
- 📊 Analytics
- 🗂 Database
""")
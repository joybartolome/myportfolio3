import streamlit as st

st.title("📁 My Projects")

projects = {
    "E-Attendance System": "A system that tracks attendance with reports.",
    "SAOD Web App": "A platform that promotes local products.",
    "Banking System": "Handles transactions and financial analytics."
}

for name, desc in projects.items():
    with st.expander(name):
        st.write(desc)
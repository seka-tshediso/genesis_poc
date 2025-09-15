import streamlit as st

st.set_page_config(
    page_title="Genesis Analytics SAM Q&A",
    page_icon="📊",
)

st.title("Genesis Analytics SAM Q&A Assistant")
st.markdown("""
This application provides three key tools:

* **Chat:** An AI-powered assistant to answer questions about the South African economy using a Social Accounting Matrix (SAM).
* **Dashboard:** A visual dashboard showcasing key economic data.
* **About:** Information about the solution and the underlying data.

Use the sidebar on the left to navigate between pages.
""")
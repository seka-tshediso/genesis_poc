import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
)

st.title("About this Solution")
st.markdown("""
This application is a proof of concept developed by Genesis Analytics to demonstrate the power of combining Generative AI with structured economic data.

### The Social Accounting Matrix (SAM)

A Social Accounting Matrix (SAM) is a comprehensive, economy-wide data framework that shows the flows of all economic transactions within a country. It provides a detailed snapshot of the relationships between industries, households, government, and the rest of the world.

### The Multiplier Matrix

The multiplier matrix is derived from the SAM. It quantifies the total impact on an economy from a change in demand. For example, it can show how a R1 million investment in the construction industry affects the entire economy, including indirect and induced impacts on other sectors.

### Underlying Technologies

* **Streamlit**: The web application framework used to build this interactive user interface.
* **LangChain**: The framework that orchestrates the connection between the AI model and the database.
* **Google Gemini**: The large language model (LLM) that powers the conversational AI.
* **SQLite**: The lightweight database that stores the SAM and multiplier matrix data.

This tool aims to make complex economic analysis accessible and intuitive for a broader audience.
""")
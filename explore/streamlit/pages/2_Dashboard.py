import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

# --- Load Environment Variables ---
load_dotenv()

# --- Database Connection (Cached) ---
@st.cache_resource(show_spinner=False)
def get_db_engine():
    """Establishes and caches the database connection."""
    db_file = '/home/tshediso/qna/genesis/data/db/sam_data_db.db'
    try:
        engine = create_engine(f"sqlite:///{db_file}")
        return engine
    except Exception as e:
        st.error(f"Failed to connect to the database: {e}")
        st.stop()

# --- Get Data from a Selected Table (Cached) ---
# NOTE: The 'engine' parameter has a leading underscore to prevent hashing.
@st.cache_data(show_spinner="Fetching data...")
def get_table_data(_engine, table_name):
    """
    Queries the database to get all data from the selected table.
    """
    try:
        query = f"SELECT * FROM {table_name}"
        df = pd.read_sql(query, _engine)
        return df
    except Exception as e:
        st.error(f"An error occurred while querying table '{table_name}': {e}")
        return pd.DataFrame() # Return an empty DataFrame on error

# --- App Page Configuration ---
st.set_page_config(
    page_title="Dashboard",
    page_icon="📈",
)

st.title("Economic Data Dashboard")
st.markdown("Use the sidebar to explore the underlying economic data.")

# Get the database engine
db_engine = get_db_engine()

# --- Sidebar for Table Selection ---
st.sidebar.header("Data Source Selection")
selected_table = st.sidebar.selectbox(
    "Choose a table to view:",
    (
        "gold_sam_2018",
        "gold_multiplier_matrix",
        "silver_industry_bridge",
        "silver_product_bridge"
    )
)

# --- Display Data for the Selected Table ---
if selected_table:
    st.subheader(f"Data from `{selected_table}`")
    
    # Pass the engine to the function
    df = get_table_data(db_engine, selected_table)
    
    if not df.empty:
        st.dataframe(df)
        
    st.info(f"Showing the first {len(df)} rows of data.")
# ... (existing imports) ...
import streamlit as st
import getpass
import os
from sqlalchemy import create_engine
from langchain.sql_database import SQLDatabase
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_sql_agent
from langchain.agents.agent_types import AgentType
from langchain.agents.agent_toolkits import SQLDatabaseToolkit
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv

# --- Load Environment Variables ---
# This will load the variables from your .env file
load_dotenv() 

# --- App Title and Description ---
st.set_page_config(page_title="Genesis Analytics SAM Q&A Assistant", page_icon="📊")

st.title("Genesis Analytics SAM Q&A Assistant")

st.markdown("""
Welcome! I am an AI-powered assistant designed to help you analyze South Africa's economy using a Social Accounting Matrix (SAM) and a multiplier matrix.
""")

# --- LangChain and Database Setup (Cached) ---
@st.cache_resource(show_spinner=False)
def setup_agent():
    """Sets up and caches the LangChain agent to avoid re-initialization."""
    
    # Check if the API key is available in the environment
    if "GOOGLE_API_KEY" not in os.environ:
        st.error("GOOGLE_API_KEY not found. Please ensure it is set in your .env file.")
        st.stop()
    
    # Define the path to your database file
    db_file = '/home/tshediso/qna/genesis/data/db/sam_data_db.db'

    try:
        llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash-latest", temperature=0)
        db_engine = create_engine(f"sqlite:///{db_file}")
        db = SQLDatabase(db_engine)
        toolkit = SQLDatabaseToolkit(db=db, llm=llm)

        agent_executor = create_sql_agent(
            llm=llm,
            toolkit=toolkit,
            verbose=True,
            agent_type=AgentType.OPENAI_FUNCTIONS
        )

        prompt_template = """
        You are an expert economic analyst for Genesis Analytics. Your job is to answer questions about the economic structure of South Africa using a Social Accounting Matrix (SAM) and a multiplier matrix.

        Here are the key tables and their schemas in the database:
        - `gold_sam_2018`: A table of economic transactions with columns `from_account`, `to_account`, and `value_zar_m`. All values are in millions of ZAR.
        - `gold_multiplier_matrix`: A table of economic multipliers with columns `from_account`, `to_account`, and `value`. The `value` represents the total economic impact (direct, indirect, and induced) on the `to_account` for every R1 of output from the `from_account`.
        - `silver_industry_bridge`: A lookup table with `industry_code` and `industry_name`.
        - `silver_product_bridge`: A lookup table with `product_code` and `product_name`.

        When a user asks a question about an economic impact or multiplier effect, you must use the `gold_multiplier_matrix` table. For questions about simple monetary flows or transactions, use the `gold_sam_2018` table.

        The user's question is: {input}
        """

        return agent_executor, prompt_template

    except Exception as e:
        st.error(f"Failed to set up the AI agent: {e}")
        st.stop()
        
# Get the agent and prompt template from the cached function
agent_executor, prompt_template = setup_agent()

# --- Initialize chat history ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Display chat messages from history on app rerun ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- Main chat input area ---
# This is where the user will type their question
if user_question := st.chat_input("Ask your question here..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_question})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(user_question)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        with st.spinner("Analyzing your query..."):
            final_prompt = prompt_template.format(input=user_question)
            try:
                response = agent_executor.run(final_prompt)
                st.markdown(response)
            except Exception as e:
                st.error(f"An error occurred while processing your request: {e}")
                st.markdown("I was unable to process that query. Please try rephrasing your question.")
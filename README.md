# Report: Feasibility of an LLM-Powered Economic Q&A Assistant

## Introduction

This report details the successful development of a Proof of Concept (POC) to investigate the feasibility and effectiveness of using a Large Language Model (LLM) to create a question-and-answer AI assistant for economic analysis. The project's core objective was to determine if an LLM could accurately and reliably query a structured database, interpret the results, and provide meaningful responses in natural language.

We used a Social Accounting Matrix (SAM) model as the foundation for this POC. A SAM is a complex, data-intensive economic model that is an ideal test case for demonstrating the power of this technology. By proving that an AI can handle a SAM, we can confidently assert the feasibility of using LLMs for a wide range of analytical tasks within an organization like Genesis Analytics.

## 1. Data Foundation: The Social Accounting Matrix (SAM)

The project's success was dependent on building a robust and reliable data foundation. The following tables from Statistics South Africa (Stats SA) were used to construct our base economic model for 2018.

### **Tables Used and Their Purpose:**

* **SupplyTable2018:** This table, along with its counterpart, is the cornerstone of the SAM. It provides a detailed breakdown of all the goods and services (products) supplied by each industry in the economy. This is used to understand the structure of production.
* **UseTable2018:** This table complements the Supply table by showing how products are used as inputs for production by different industries and for final consumption by other economic agents.
* **IndustryList2018 & ProductList2018:** These two tables were critical for a successful LLM application. They act as **bridge tables**, providing a consistent mapping between cryptic codes (e.g., `I1`, `P1`) and human-readable names (e.g., "Agriculture," "Cereals"). This is essential for the LLM to correctly understand and respond to natural language queries.
* **TotalSupplyTable2018 & TotalUseTable2018:** These tables contain high-level aggregate data on taxes, imports, and consumption by institutions (households, government). This data is crucial for building a complete and balanced SAM.

## 2. The ETL Pipeline: From Raw Data to an AI-Ready Database

A major part of this project involved building a data pipeline to transform the raw Stats SA data into a clean, query-ready database. We used a **medallion data architecture**  to ensure data quality and integrity at every step.

### **The Medallion Architecture and Its Benefits:**

* **Bronze Layer (Raw Data):** The raw CSV files were loaded directly into a SQLite database without any modifications. This provides a single source of truth and a historical record of the original data. The primary benefit is **immutability and auditability**.
* **Silver Layer (Cleaned & Conformed):** This is where we performed the core data engineering work. We restructured the data into a normalized format. We transformed the wide-format Supply and Use tables into a long format, where each row represents a single transaction. This "tidy" data structure is the best practice for relational databases and is crucial for an LLM to accurately query. We also created our clean bridge tables, which are vital for consistency.
* **Gold Layer (Optimized & Modeled):** This is the final, unified layer. We consolidated the clean Supply and Use data into a single `gold_sam_2018` table. This table, along with a separate `gold_multiplier_matrix` table (derived from the SAM), serves as the LLM's primary knowledge base. This layer is optimized for the specific analytical tasks required by the application.

This architecture's key benefit is that it provides a scalable, repeatable, and verifiable process for turning raw data into an intelligent data asset.

## 3. Technology Stack

The following technologies were used to build and test the POC:

* **Python with Jupyter Notebooks:** For rapid development, data exploration, and documenting the ETL pipeline. 
* **Pandas:** The primary library for data manipulation and transformation.
* **SQLite:** A lightweight, serverless, file-based database used for local data storage, providing a structured environment for our ETL process.
* **LangChain:** A powerful LLM orchestration framework used to connect our database to the AI.
* **Gemini API:** The large language model that acts as the "brain" of the Q&A assistant, translating natural language into SQL and generating conversational responses.

## 4. Results and Feasibility Assessment

The results of the POC are highly encouraging and demonstrate the significant potential of this technology.

### **Key Results from the Code:**

* **Successful Multiplier Calculation:** The Python script successfully converted the `gold_sam_2018` table into a square matrix and performed the complex matrix inverse calculation to produce the `gold_multiplier_matrix`. This proves that the system can handle the core analytical engine of the SAM model.
* **Verified Data Integrity:** We implemented a critical data integrity check that confirmed the sum of values from our Silver layer tables was identical to the sum of values in the final Gold layer. This proves that our ETL pipeline is robust and that no data was lost during the transformation.
* **Functional Q&A Agent:** The LangChain agent, when connected to the Gemini API, was able to successfully interpret natural language questions and generate correct SQL queries to retrieve data from the database. It demonstrated the ability to differentiate between a simple transactional query and a complex multiplier query.

### **Conclusion: Is This Approach Feasible?**

Based on the successful development and testing of this POC, the use of LLMs to create a question-and-answer AI assistant for economic analysis is **highly feasible and effective**.

This approach offers Genesis Analytics a powerful new capability:
* **Accelerated Insights:** Clients can receive immediate, data-driven answers to complex questions, moving beyond traditional static reports.
* **Enhanced Accessibility:** The complexity of the underlying SAM model is abstracted away by a simple, conversational interface, making powerful economic analysis accessible to a wider audience.
* **Actionable Intelligence:** By connecting natural language to the multiplier matrix, the assistant can help the Shared Value team quantify the tangible economic impact of their clients' projects, strengthening their value proposition.

This POC provides a clear path forward for Genesis Analytics to leverage LLMs to create innovative, data-driven solutions that provide significant value to both their internal teams and their clients.

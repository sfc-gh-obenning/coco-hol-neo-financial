import streamlit as st
from components import render_session_header, render_prompt, render_explanation, render_technologies_used, render_key_concepts, render_what_you_built

render_session_header(1, "Data Prep", "9:10 AM", "20 min", "Database, schema, warehouse, and 10 operational tables loaded from CSV")

render_technologies_used([
    {"name": "Database & Schema", "description": "Snowflake's organizational hierarchy for objects. A database contains schemas, and schemas contain tables, views, and other objects.", "icon": "database"},
    {"name": "CSV File Format", "description": "Snowflake can infer schema and load data directly from CSV files using file formats and COPY INTO commands.", "icon": "table_chart"},
    {"name": "Virtual Warehouse", "description": "Snowflake's compute engine. A warehouse provides the CPU and memory to execute queries and load data.", "icon": "memory"},
])


PROMPT_1_1 = """Create the following Snowflake objects for our Neo Financial AI workshop:

1. A database called FINTECH_AI
2. A schema called OPS inside that database
3. A stage called DATA in the schema OPS with a directory table and server side encryption
3. A warehouse called FINTECH_WH (size MEDIUM, auto-suspend after 60 seconds, auto-resume enabled)
4. Set the session context to use these objects

Execute all SQL and confirm each object was created."""

render_prompt("Prompt 1.1", "Create Database, Schema & Warehouse", PROMPT_1_1)

render_explanation("What this prompt does", """
Creates the foundational Snowflake objects:

```sql
CREATE DATABASE FINTECH_AI;
CREATE SCHEMA FINTECH_AI.OPS;
CREATE WAREHOUSE FINTECH_WH
  WAREHOUSE_SIZE = 'MEDIUM'
  AUTO_SUSPEND = 60
  AUTO_RESUME = TRUE;

USE DATABASE FINTECH_AI;
USE SCHEMA OPS;
USE WAREHOUSE FINTECH_WH;
```
""")


PROMPT_1_2 = """In FINTECH_AI.OPS, the 10 CSV files have been uploaded to an internal stage called DATA.

For all 10 tables (CUSTOMERS, MERCHANTS, PRODUCTS, TRANSACTIONS, ACCOUNT_BALANCES, REWARDS_REDEMPTIONS, DAILY_METRICS, CUSTOMER_SUPPORT_TICKETS, COMPLIANCE_REPORTS, PRODUCT_REVIEWS):

1. Create a file format (CSV with PARSE_HEADER=TRUE, FIELD_OPTIONALLY_ENCLOSED_BY='"')
2. Create the tables with appropriate column types inferred from the data. Ensure to convert the column names to uppercase.
3. Load the data

Use CREATE TABLE with INFER_SCHEMA from a stage and then COPY INTO them. The key requirement is that all 10 tables are created and populated.

Execute all SQL."""

st.markdown("""
**Before running the prompt below, download the CSV files and upload them to the `DATA` stage:**

1. Download the zip file containing all CSVs: [fintech_data.zip](https://github.com/sfc-gh-obenning/coco-hol-neo-financial/raw/main/workshop_guide/data/fintech_data.zip)
2. Unzip the file on your computer to get the individual CSV files.
3. Using Snowsight, use the Horizon Catalog to browse to the `FINTECH_AI.OPS.DATA` stage and upload all CSV files.
4. Then copy the prompt below into Cortex Code and execute.
""")

render_prompt("Prompt 1.2", "Load and Create Tables from CSV", PROMPT_1_2)

render_explanation("What this prompt does", """
Loads all operational data tables from CSV files uploaded to the internal stage `DATA`:

```sql
CREATE OR REPLACE FILE FORMAT csv_format
  TYPE = CSV
  PARSE_HEADER = TRUE
  FIELD_OPTIONALLY_ENCLOSED_BY = '"';

CREATE OR REPLACE TABLE TRANSACTIONS
  USING TEMPLATE (
    SELECT ARRAY_AGG(OBJECT_CONSTRUCT(*))
    FROM TABLE(INFER_SCHEMA(
      LOCATION => '@FINTECH_AI.OPS.DATA/transactions.csv',
      FILE_FORMAT => 'csv_format'
    ))
  );

COPY INTO TRANSACTIONS
  FROM @FINTECH_AI.OPS.DATA/transactions.csv
  FILE_FORMAT = csv_format;
```

**The tables**:
| Table | Type | Rows | Description |
|-------|------|------|-------------|
| PRODUCTS | Dimension | 8 | Neo's financial product offerings (cards, savings, investing) |
| CUSTOMERS | Dimension | 15 | Customer profiles with segments, tiers, and provinces |
| MERCHANTS | Dimension | 20 | Partner and non-partner merchants with reward rates |
| TRANSACTIONS | Fact | 250 | Card transaction records with amounts, rewards, channels |
| ACCOUNT_BALANCES | Fact | 150 | Daily balance snapshots for savings/investment accounts |
| REWARDS_REDEMPTIONS | Fact | 180 | Cashback and partner reward redemption records |
| DAILY_METRICS | Time-series | 365 | Daily app signups, active users, transaction volume, churn |
| CUSTOMER_SUPPORT_TICKETS | Unstructured | 40 | Detailed support ticket descriptions |
| COMPLIANCE_REPORTS | Unstructured | 25 | AML, KYC, FINTRAC, and privacy audit reports |
| PRODUCT_REVIEWS | Unstructured | 30 | App store and Trustpilot reviews |
""")


PROMPT_1_3 = """Run a query in FINTECH_AI.OPS that shows every table name and its row count, ordered by row count descending. Format it nicely."""

render_prompt("Prompt 1.3", "Verify All Data Tables", PROMPT_1_3)

render_explanation("What this prompt does", """
A quick verification query. You should see approximately **1,549 total rows** across 10 tables.
""")


render_key_concepts([
    {"term": "Internal Stage", "definition": "A named Snowflake stage that stores files within Snowflake's managed storage. Files are uploaded via Snowsight UI or PUT command."},
    {"term": "INFER_SCHEMA", "definition": "A Snowflake table function that automatically detects column names and types from files in a stage."},
    {"term": "File Format", "definition": "A named object specifying how to parse files (CSV delimiters, headers, quoting). Created once and reused across multiple COPY INTO operations."},
])

render_what_you_built([
    "FINTECH_AI database and OPS schema",
    "FINTECH_WH warehouse (Medium, auto-suspend 60s)",
    "10 operational data tables loaded from CSV (~1,549 total rows)",
])

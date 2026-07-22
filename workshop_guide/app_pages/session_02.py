import streamlit as st
from components import render_session_header, render_prompt, render_explanation, render_technologies_used, render_key_concepts, render_what_you_built

render_session_header(2, "Cortex Analyst & Semantic Views", "9:30 AM", "30 min", "Semantic view with relationships, metrics, and natural language queries")

render_technologies_used([
    {"name": "Cortex Analyst", "description": "Snowflake's text-to-SQL engine that converts natural language questions into SQL queries using a semantic view to understand your data's business meaning.", "icon": "chat"},
    {"name": "Semantic View", "description": "A first-class Snowflake object (CREATE SEMANTIC VIEW) that describes your data in business terms: tables, relationships, facts, dimensions, metrics, and synonyms.", "icon": "description"},
    {"name": "AI_SQL_GENERATION", "description": "Custom instructions embedded in the semantic view that guide how Cortex Analyst generates SQL — providing domain context and disambiguation hints.", "icon": "auto_fix_high"},
])


PROMPT_2_1 = """/semantic_studio In FINTECH_AI.OPS, create a semantic view called FINTECH_OPERATIONS_VIEW for use with Cortex Analyst. It should cover these tables: TRANSACTIONS, CUSTOMERS, MERCHANTS, PRODUCTS, ACCOUNT_BALANCES, REWARDS_REDEMPTIONS, DAILY_METRICS.

Include:
- Relationships between the tables following these rules:
  - Do NOT specify join_type — omit it entirely (the proto enum doesn't accept string values like many_to_one)
  - Convention: left_table = fact/many side, right_table = dimension/one side (put the table with many rows as left_table)
  - Define primary_key.columns on dimension tables (CUSTOMERS, MERCHANTS, PRODUCTS) so the engine knows the "one" side
  - Use this template for each relationship:
    relationships:
      - name: <descriptive_name>
        left_table: <FACT_TABLE>
        right_table: <DIMENSION_TABLE>
        relationship_columns:
          - left_column: <FK_COLUMN>
            right_column: <PK_COLUMN>
  - Relationships needed: TRANSACTIONS → CUSTOMERS (via CUSTOMER_ID), TRANSACTIONS → MERCHANTS (via MERCHANT_ID), TRANSACTIONS → PRODUCTS (via PRODUCT_ID), ACCOUNT_BALANCES → CUSTOMERS (via CUSTOMER_ID), ACCOUNT_BALANCES → PRODUCTS (via PRODUCT_ID), REWARDS_REDEMPTIONS → CUSTOMERS (via CUSTOMER_ID)
- Facts for key numeric columns: AMOUNT, REWARDS_EARNED (transactions), BALANCE, INTEREST_RATE_PCT (account_balances), POINTS_USED, DOLLAR_VALUE (rewards), NEW_SIGNUPS, ACTIVE_USERS, TRANSACTION_VOLUME_CAD, TRANSACTION_COUNT, APP_OPENS, CHURN_RATE_PCT (daily_metrics)
- Dimensions for categorical columns: SEGMENT, TIER, PROVINCE (customers), CATEGORY, IS_PARTNER (merchants), PRODUCT_TYPE (products), STATUS, CHANNEL (transactions), REWARD_TYPE (rewards)
- Add useful SYNONYMS (e.g., "spend" → AMOUNT, "cashback" → REWARDS_EARNED, "churn" → CHURN_RATE_PCT, "signups" → NEW_SIGNUPS)
- Metrics: total_transaction_volume (SUM of AMOUNT), average_transaction_value (AVG of AMOUNT), total_rewards_earned (SUM of REWARDS_EARNED), average_balance (AVG of BALANCE), total_signups (SUM of NEW_SIGNUPS)
- An AI_SQL_GENERATION instruction with domain context: This is a digital banking platform. 'Spend' refers to transaction amounts. 'Partner merchants' have IS_PARTNER=TRUE and offer boosted cashback rates. Tiers are Standard < Gold < Platinum. Segments include Young Professional, Student, Family, and Small Business. CHURN_RATE_PCT is a daily metric showing the percentage of users who became inactive.

Execute the SQL and confirm with DESCRIBE SEMANTIC VIEW."""

render_prompt("Prompt 2.1", "Create the Semantic View", PROMPT_2_1)

render_explanation("What this prompt does", """
Creates a **semantic view** — a first-class Snowflake object that enables natural language to SQL.

Key relationships in the semantic view:
- **TRANSACTIONS** is the central fact table connecting to CUSTOMERS, MERCHANTS, and PRODUCTS
- **ACCOUNT_BALANCES** links savings/investment products to customers
- **REWARDS_REDEMPTIONS** tracks cashback and partner offer usage by customer
- **DAILY_METRICS** stands alone as a time-series aggregate (no foreign keys)

The metrics enable questions like "What's the total cashback earned by Platinum customers at partner merchants?" without users needing to know SQL joins.
""")


PROMPT_2_2 = """Ask Cortex Analyst these questions using FINTECH_AI.OPS.FINTECH_OPERATIONS_VIEW:

1. "What is the total transaction volume by customer segment?"
2. "Which partner merchants generate the most cashback rewards?"
3. "Show me the average account balance by product type for active accounts"
4. "What are the daily signup trends for the last 30 days?"


Show the generated SQL and results for each."""

render_prompt("Prompt 2.2", "Test with Natural Language Queries", PROMPT_2_2)

st.info("""
:material/lightbulb: **You can also test these in the Cortex Analyst UI!**

In Snowsight, navigate to **AI & ML → Cortex Analyst** in the left sidebar. Select your `FINTECH_OPERATIONS_VIEW` semantic view, and you'll see a playground where you can type natural language questions interactively.
""")

render_explanation("What this prompt does", """
Tests Cortex Analyst across different question types to validate the semantic view definitions.

Each question tests a different capability:
1. **Aggregation with grouping** — Tests JOIN between TRANSACTIONS and CUSTOMERS, grouped by SEGMENT
2. **Filtered aggregation** — Tests the IS_PARTNER filter and SUM of REWARDS_EARNED
3. **Multi-table join with filter** — Tests ACCOUNT_BALANCES + PRODUCTS join with ACCOUNT_STATUS filter
4. **Time-series analysis** — Tests date filtering on DAILY_METRICS
""")


PROMPT_2_3 = """Now expand our FINTECH_OPERATIONS_VIEW in FINTECH_AI.OPS:

Add these calculated metrics to the semantic view:
1. A metric called "reward_rate_effectiveness" that calculates total rewards earned divided by total transaction volume (as a percentage)
2. A metric called "customer_lifetime_value" that calculates average monthly spend × 12 for each customer segment
3. Add a time-based dimension for TRANSACTION_DATE that enables "last 7 days", "this month", "year to date" filtering

Test with: "What is the reward rate effectiveness for each merchant category?" 

Execute all SQL."""

render_prompt("Prompt 2.3", "Expand the Semantic View", PROMPT_2_3)

render_explanation("What this prompt does", """
Demonstrates iterative semantic view development — adding calculated metrics.

The expansion adds:
- **Calculated metrics** that combine multiple facts (reward_rate_effectiveness divides rewards by volume)
- **Derived metrics** that project values (customer_lifetime_value annualizes monthly spend)
- **Time intelligence** that enables relative date filtering without users specifying exact dates
""")


render_key_concepts([
    {"term": "Cortex Analyst", "definition": "Snowflake's text-to-SQL engine. Converts natural language to SQL using a semantic view for context."},
    {"term": "Semantic View", "definition": "A first-class Snowflake object mapping tables to business concepts. Contains relationships, facts, dimensions, metrics, synonyms, and AI instructions."},
    {"term": "AI_SQL_GENERATION", "definition": "Custom instructions guiding SQL generation. Essential for domain-specific terminology."},
])

render_what_you_built([
    "FINTECH_OPERATIONS_VIEW semantic view with domain-specific metrics",
    "Natural language queries validated against the view",
    "Expanded view with calculated metrics",
])

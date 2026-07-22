import streamlit as st
from components import render_session_header, render_prompt, render_explanation, render_technologies_used, render_key_concepts, render_what_you_built

render_session_header(4, "Cortex Agents", "10:35 AM", "25 min", "Cortex Agent with Analyst + Search + custom tools")

render_technologies_used([
    {"name": "Cortex Agent (CREATE AGENT)", "description": "An orchestrating AI that plans tasks, selects tools, executes them, reflects on results, and generates responses.", "icon": "smart_toy"},
    {"name": "Tool Orchestration", "description": "The Agent automatically routes questions to the right tool: Cortex Analyst for structured data, Cortex Search for documents, custom UDFs for logic.", "icon": "route"},
    {"name": "Custom Tools (UDFs)", "description": "User-defined functions that extend Agent capabilities with custom business logic.", "icon": "build"},
])


PROMPT_4_1 = """In FINTECH_AI.OPS, create a Cortex Agent called FINTECH_ASSISTANT.

It should:
- Use auto as the orchestration model
- Have two tools: the FINTECH_OPERATIONS_VIEW semantic view (for structured data queries) and the FINTECH_KNOWLEDGE_SEARCH Cortex Search service (for unstructured document search)
- Include instructions defining it as the Neo Financial Operations Assistant — a helpful AI that answers questions about transaction data, customer analytics, rewards programs, and operational compliance, guiding it to use structured data for transaction analytics, customer segmentation, reward program performance, and daily operational metrics and search for support ticket issues, compliance reports, regulatory findings, and customer feedback/reviews
- Mention domain context: Neo Financial is a Canadian digital bank offering credit cards, savings accounts, and investing. Key concepts: partner merchants offer boosted cashback, tiers (Standard/Gold/Platinum) reflect spending levels, compliance follows FINTRAC/OSFI/PIPEDA regulations.
- Include 3-4 sample questions spanning both tools

Execute and show confirmation."""

render_prompt("Prompt 4.1", "Create the Cortex Agent", PROMPT_4_1)

render_explanation("What this prompt does", """
Creates a **Cortex Agent** combining structured analytics with document search:

- **Structured questions** → routed to Cortex Analyst via the semantic view
- **Unstructured questions** → routed to Cortex Search
- **Mixed questions** → Agent uses both tools and synthesizes
""")


PROMPT_4_2 = """Test our FINTECH_ASSISTANT with these queries:

1. "What is the total transaction volume by province this year?" (structured — uses Analyst)
2. "What fraud-related incidents have been reported recently?" (unstructured — uses Search)
3. "Which customer segments generate the most rewards, and are there any related support complaints about reward changes?" (mixed — uses both tools)

Show the responses and note which tools the agent selected."""

render_prompt("Prompt 4.2", "Test the Agent", PROMPT_4_2)

render_explanation("What this prompt does", """
Tests the agent with structured, unstructured, and mixed queries to validate tool routing.
""")


PROMPT_4_3 = """In FINTECH_AI.OPS, add a custom tool to the agent:

1. Create a UDF:

```sql
CREATE OR REPLACE FUNCTION FINTECH_AI.OPS.CALCULATE_CUSTOMER_HEALTH_SCORE(
    monthly_spend FLOAT,
    rewards_redeemed FLOAT,
    support_tickets INT,
    account_age_months INT
)
RETURNS VARCHAR
LANGUAGE SQL
AS
$$
    SELECT CASE
        WHEN monthly_spend > 3000 AND support_tickets = 0 AND account_age_months > 12
            THEN 'Excellent — High-value loyal customer with no issues'
        WHEN monthly_spend > 1500 AND support_tickets <= 1
            THEN 'Good — Active customer with minimal friction'
        WHEN monthly_spend > 500 AND support_tickets <= 2
            THEN 'Fair — Moderate engagement, monitor for churn risk'
        WHEN support_tickets > 3 OR monthly_spend < 200
            THEN 'At Risk — Low activity or high support burden'
        ELSE 'Neutral — Insufficient data for scoring'
    END
$$;
```

2. Recreate FINTECH_ASSISTANT with CALCULATE_CUSTOMER_HEALTH_SCORE as an additional tool.

3. Test with: "What is the health score for a customer who spends $4500/month, has redeemed $120 in rewards, filed 0 support tickets, and has been a member for 18 months?"

Execute all SQL."""

render_prompt("Prompt 4.3", "Agent with Custom Tool", PROMPT_4_3)

render_explanation("What this prompt does", """
Adds a **custom UDF tool** for domain-specific calculations. The Agent can now query data, search documents, AND run custom business logic.
""")


render_key_concepts([
    {"term": "Cortex Agent", "definition": "A Snowflake object that orchestrates LLMs, Analyst, Search, and custom tools to answer complex questions."},
    {"term": "Tool Routing", "definition": "The Agent selects the right tool for each question based on the question type and tool descriptions."},
    {"term": "Custom Tools", "definition": "SQL UDFs registered as Agent tools. Enable domain-specific calculations and business logic."},
])

render_what_you_built([
    "FINTECH_ASSISTANT — Cortex Agent with Analyst + Search tools",
    "Tested structured, unstructured, and mixed queries",
    "CALCULATE_CUSTOMER_HEALTH_SCORE as a custom tool",
    "Enhanced agent with three tool types",
])

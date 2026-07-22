import streamlit as st
from components import render_session_header, render_prompt, render_explanation, render_technologies_used, render_key_concepts, render_what_you_built

render_session_header(3, "Cortex Search", "10:00 AM", "25 min", "Knowledge base, Cortex Search service, and RAG query pattern")

render_technologies_used([
    {"name": "Cortex Search Service", "description": "A managed hybrid search engine combining vector (semantic) and keyword search with automatic reranking. Created with a single SQL statement.", "icon": "search"},
    {"name": "RAG (Retrieval Augmented Generation)", "description": "A pattern that retrieves relevant documents first, then passes them as context to an LLM for grounded answer generation.", "icon": "hub"},
    {"name": "SEARCH_PREVIEW", "description": "SQL function to query a Cortex Search Service. Supports text queries, column selection, filtering, and result limits.", "icon": "preview"},
])


PROMPT_3_1 = """In FINTECH_AI.OPS:

1. First, create a unified text table for search called FINTECH_KNOWLEDGE_BASE that combines:
   - CUSTOMER_SUPPORT_TICKETS: doc_id = TICKET_ID, doc_type = 'support_ticket', content = DESCRIPTION, metadata_category = CATEGORY, metadata_priority = URGENCY, doc_date = CREATED_DATE
   - COMPLIANCE_REPORTS: doc_id = REPORT_ID, doc_type = 'compliance_report', content = DESCRIPTION, metadata_category = REPORT_TYPE, metadata_priority = TRIGGER, doc_date = REPORT_DATE
   - PRODUCT_REVIEWS: doc_id = REVIEW_ID, doc_type = 'product_review', content = REVIEW_TEXT, metadata_category = PLATFORM, metadata_priority = CAST(RATING AS VARCHAR), doc_date = REVIEW_DATE

2. Then create a Cortex Search Service:
   CREATE OR REPLACE CORTEX SEARCH SERVICE FINTECH_KNOWLEDGE_SEARCH
     ON content
     ATTRIBUTES metadata_category, metadata_priority, doc_type
     WAREHOUSE = FINTECH_WH
     TARGET_LAG = '1 hour'
     EMBEDDING_MODEL = 'snowflake-arctic-embed-l-v2.0'
     AS (
       SELECT doc_id, doc_type, content, metadata_category, metadata_priority, doc_date
       FROM FINTECH_KNOWLEDGE_BASE
     );

Execute all SQL. Then verify with SHOW CORTEX SEARCH SERVICES."""

render_prompt("Prompt 3.1", "Create Cortex Search Service", PROMPT_3_1)

render_explanation("What this prompt does", """
Builds a unified knowledge base from unstructured text sources and creates a hybrid search service.

The search service automatically embeds, indexes, and serves results with auto-refresh when source data changes.
""")


PROMPT_3_2 = """In FINTECH_AI.OPS, query our FINTECH_KNOWLEDGE_SEARCH service using SEARCH_PREVIEW:

1. Search for "fraud detection card stolen" — find relevant support tickets and compliance reports
2. Search for "interest rate savings" — find customer complaints and reviews about rate changes
3. Search for "AML FINTRAC reporting" — find compliance and regulatory documents
4. Search for "app crash bug" with filter doc_type = 'product_review' — find only app-related reviews

Execute all searches and show results."""

render_prompt("Prompt 3.2", "Query the Search Service", PROMPT_3_2)

render_explanation("What this prompt does", """
Tests different search capabilities across the document corpus:

Each query tests a different search pattern:
1. **Cross-document search** — Finds fraud-related content across support tickets AND compliance reports
2. **Semantic matching** — Finds interest rate content even when exact terms differ
3. **Domain terminology** — Tests that regulatory acronyms retrieve relevant compliance documents
4. **Filtered search** — Uses metadata_category filter to restrict results to a single document type
""")


PROMPT_3_3 = """In FINTECH_AI.OPS, implement a RAG pattern:

1. Question: "What are the most common customer complaints, their root causes, and what improvements should Neo Financial prioritize?"

2. Retrieve top 5 documents from FINTECH_KNOWLEDGE_SEARCH, then pass to SNOWFLAKE.CORTEX.COMPLETE() with instructions to answer ONLY from the provided documents, cite doc_ids, and structure the answer with: 1) Common incident types, 2) Root causes, 3) Effective measures, 4) Recommendations.

Use claude-sonnet-4-6 as the model. Execute and show the RAG response."""

render_prompt("Prompt 3.3", "RAG Pattern: Search + Generate", PROMPT_3_3)

render_explanation("What this prompt does", """
Implements the full **RAG** pattern: retrieve relevant documents, then generate a grounded answer with citations.
""")


render_key_concepts([
    {"term": "Cortex Search Service", "definition": "A managed hybrid search engine created with SQL. Handles embedding, indexing, reranking, and auto-refresh automatically."},
    {"term": "RAG", "definition": "Retrieval Augmented Generation: retrieve documents, include as context in LLM prompt, generate grounded answer."},
    {"term": "Hybrid Search", "definition": "Combining vector search (semantic similarity) with keyword search (exact matching). Better than either alone."},
])

render_what_you_built([
    "FINTECH_KNOWLEDGE_BASE — unified document table",
    "FINTECH_KNOWLEDGE_SEARCH — Cortex Search service with hybrid search",
    "Search queries across multiple document types",
    "Full RAG pipeline for grounded Q&A",
])

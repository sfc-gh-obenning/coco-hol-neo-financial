import streamlit as st

st.title("Workshop agenda")

AGENDA = [
    ("8:30 AM", "Arrival & Coffee", None, None),
    ("9:00 AM", "Welcome & Workshop Overview", None, None),
    ("9:10 AM", "Session 1: Data Prep", "20 min", "1"),
    ("9:30 AM", "Session 2: Cortex Analyst & Semantic Views", "30 min", "2"),
    ("10:00 AM", "Session 3: Cortex Search", "25 min", "3"),
    ("10:25 AM", ":orange-badge[BREAK]", None, None),
    ("10:35 AM", "Session 4: Cortex Agents", "25 min", "4"),
    ("11:00 AM", "Session 5: CoWork", "20 min", "5"),
    ("11:20 AM", "Session 6: Streamlit", "30 min (optional)", "6"),
]

for time, title, duration, session_num in AGENDA:
    if session_num:
        col1, col2 = st.columns([1, 4])
        col1.markdown(f"**{time}**")
        col2.markdown(f":material/play_circle: **{title}** :gray-badge[{duration}]")
    elif "BREAK" in title:
        col1, col2 = st.columns([1, 4])
        col1.markdown(f"**{time}**")
        col2.markdown(f"{title}")
    else:
        col1, col2 = st.columns([1, 4])
        col1.markdown(f"**{time}**")
        col2.markdown(f":gray[{title}]")

st.space("medium")

st.markdown("##### What you'll build by end of session")
st.markdown("""
| Object Type | Count | Examples |
|-------------|-------|---------|
| **Tables** | 10 | Transactions, account balances, rewards, daily metrics, support tickets |
| **Cortex Search Services** | 1 | FINTECH_KNOWLEDGE_SEARCH |
| **Semantic Views** | 1 | FINTECH_OPERATIONS_VIEW with relationships, metrics, and AI instructions |
| **Cortex Agents** | 1 | FINTECH_ASSISTANT with Analyst + Search + custom tools |
| **Streamlit Apps** | 1 | Operations dashboard with AI chat |
""")

st.space("small")

st.markdown("##### Location")
with st.container(border=True):
    st.markdown("""
:material/location_on: **Snowflake Office, Vancouver, BC**

August 15, 2025 — 9:00 AM to 12:00 PM
""")

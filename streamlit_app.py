import streamlit as st
from app.retrieval.qa import answer
from app.agents.gap_detector import find_conflicts
from app.agents.story_generator import generate_stories

st.set_page_config(page_title="BA Copilot", layout="wide")
st.title("BA Copilot")
st.caption("Ask questions about your business documents and find contradictions between them.")

tab_ask, tab_conflicts, tab_stories = st.tabs(["Ask a question", "Find conflicts", "User stories"])

with tab_ask:
    question = st.text_input("Your question", placeholder="What is the minimum credit score?")
    if st.button("Get answer") and question:
        with st.spinner("Searching documents..."):
            st.write(answer(question))

with tab_conflicts:
    if st.button("Find conflicts"):
        with st.spinner("Comparing documents..."):
            report = find_conflicts()
        st.success(f"Found {len(report.conflicts)} conflicts")
        st.table([
            {
                "Topic": c.topic,
                "Severity": c.severity.upper(),
                "Old / document A": f"{c.document_a}: {c.statement_a}",
                "New / document B": f"{c.document_b}: {c.statement_b}",
                "Ask the stakeholder": c.suggested_question,
            }
            for c in report.conflicts
        ])


with tab_stories:
    if st.button("Generate user stories"):
        with st.spinner("Writing stories..."):
            report = generate_stories()
        st.success(f"Generated {len(report.stories)} stories")
        for s in report.stories:
            st.subheader(s.requirement_id)
            st.write(s.story)
            for criterion in s.acceptance_criteria:
                st.markdown(f"- {criterion}")
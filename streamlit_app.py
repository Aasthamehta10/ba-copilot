import streamlit as st
from app.retrieval.qa import answer
from app.agents.gap_detector import find_conflicts
from app.agents.story_generator import generate_stories
from pathlib import Path
from app.ingestion.loader import load_document
from app.ingestion.chunker import chunk_pages
from app.retrieval.vectorstore import add_chunks, collection

st.set_page_config(page_title="BA Copilot", page_icon="📋", layout="wide")

@st.cache_resource
def ensure_index():
    if collection.count() == 0:
        chunks = []
        for f in Path("data").iterdir():
            if f.is_file():
                chunks.extend(chunk_pages(load_document(f), chunk_size=300, chunk_overlap=50))
        add_chunks(chunks)
    return collection.count()


ensure_index()

SEVERITY_ICON = {"HIGH": "🔴", "MEDIUM": "🟠", "LOW": "🟢"}
EXAMPLES = [
    "What is the minimum credit score?",
    "Can self-employed people apply?",
    "How long does processing take?",
]

with st.sidebar:
    st.header("📋 BA Copilot")
    st.write("An assistant for business analysts. It works on these documents:")
    st.markdown("- old_loan_policy.txt\n- new_loan_brd.txt")
    st.divider()
    st.caption("Answers come only from the documents, and every answer names its source file.")

st.title("BA Copilot")
st.caption("Ask questions, find contradictions between old and new documents, and generate user stories.")

tab_ask, tab_conflicts, tab_stories = st.tabs(["💬 Ask a question", "⚠️ Find conflicts", "📝 User stories"])

with tab_ask:
    st.subheader("Ask about your documents")
    st.write("Try an example:")
    cols = st.columns(len(EXAMPLES))
    for col, example in zip(cols, EXAMPLES):
        if col.button(example):
            st.session_state["question"] = example
    question = st.text_input("Your question", key="question")
    if st.button("Get answer", type="primary") and question:
        with st.spinner("Searching documents..."):
            st.session_state["answer"] = answer(question)
    if "answer" in st.session_state:
        st.info(st.session_state["answer"])

with tab_conflicts:
    st.subheader("Contradictions between old and new documents")
    if st.button("Find conflicts", type="primary"):
        with st.spinner("Comparing documents..."):
            st.session_state["conflict_report"] = find_conflicts()
    conflict_report = st.session_state.get("conflict_report")
    if conflict_report:
        conflicts = conflict_report.conflicts
        high = sum(c.severity.upper() == "HIGH" for c in conflicts)
        m1, m2, m3 = st.columns(3)
        m1.metric("Conflicts found", len(conflicts))
        m2.metric("High severity", high)
        m3.metric("Medium or low", len(conflicts) - high)
        for c in conflicts:
            icon = SEVERITY_ICON.get(c.severity.upper(), "⚪")
            with st.expander(f"{icon} {c.severity.upper()} · {c.topic}"):
                left, right = st.columns(2)
                left.markdown(f"**{c.document_a}**")
                left.write(c.statement_a)
                right.markdown(f"**{c.document_b}**")
                right.write(c.statement_b)
                st.success(f"Ask the stakeholder: {c.suggested_question}")

with tab_stories:
    st.subheader("User stories from the new BRD")
    if st.button("Generate user stories", type="primary"):
        with st.spinner("Writing stories..."):
            st.session_state["story_report"] = generate_stories()
    story_report = st.session_state.get("story_report")
    if story_report:
        st.metric("Stories generated", len(story_report.stories))
        for s in story_report.stories:
            with st.expander(f"{s.requirement_id} · {s.story[:70]}..."):
                st.write(s.story)
                for criterion in s.acceptance_criteria:
                    st.markdown(f"- {criterion}")
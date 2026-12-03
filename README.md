**Live demo:** https://ba-copilot10.streamlit.app/

# BA Copilot

An AI assistant for business analysts. It answers questions about policy and
requirements documents with citations, finds contradictions between old and new
documents, and generates user stories with acceptance criteria.

## Problem
When a process changes, rules end up spread across old policies and new BRDs.
Contradictions are often found late, during testing. BA Copilot finds answers
and conflicts quickly, with sources.

## Features
- **Q&A with citations:** answers only from the documents and names the source file
- **Conflict detection:** structured output with severity and a suggested question for the stakeholder
- **User story generator:** one story per requirement, with Given/When/Then criteria

## How it works
Document -> chunks -> embeddings -> Chroma -> retrieval -> LLM -> cited answer

Stack: Python, LangChain, OpenAI, Chroma, FastAPI, Streamlit

## Results (on my test documents)
- Conflict detection: 6 of 6 planted conflicts found, 7 of 7 quotes verified verbatim
- Recall improved from 5 of 6 to 6 of 6 after prompt changes
- Story generator: 8 of 8 requirements covered
- Grounding: removing the "use only the context" instruction made the model answer from its own knowledge

## Limitations
- Tested on two small sample documents
- Scanned PDFs and tables are not handled
- Story criteria sometimes include cases the BRD does not state

## Run it
pip install -r requirements.txt
Add OPENAI_API_KEY to a .env file
streamlit run streamlit_app.py

## Screenshots

### Ask a question
![Q&A with citations](docs/ask2.png)

### Find conflicts
![Conflict detection](docs/conflicts.png)

### User stories
![User stories](docs/userstory.png)




### Version 2 (current): theme, sidebar, expandable cards

| Ask a question | Find conflicts | User stories |
|---|---|---|
| ![Ask](docs/askv2.png) | ![Conflicts](docs/findconflictsv2.png) | ![Stories](docs/userstoryv2.png) |
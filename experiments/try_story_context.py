from app.retrieval.vectorstore import get_all_chunks

chunks = [c for c in get_all_chunks() if c["source"] == "new_loan_brd.txt"]
print("Chunks from BRD:", len(chunks))
context = "\n\n".join(c["text"] for c in chunks)
print(context)
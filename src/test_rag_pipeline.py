
from src.rag_pipeline import ingest_pdf, retrieve_context

vector_store = ingest_pdf("data/Sample.pdf")

question = "What are the technical skills?"

context = retrieve_context(vector_store, question)

print("Question:", question)
print("\nRetrieved Context:")
print(context)


from src.pdf_loader import load_pdf
from src.text_splitter import split_documents
from src.vector_store import create_vector_store

documents = load_pdf("data/Sample.pdf")

chunks = split_documents(documents)

vector_store = create_vector_store(chunks)

print("Vector store created successfully!")

results = vector_store.similarity_search(
    "What are the technical skills?",
    k=3
)

for result in results:
    print(result.page_content)

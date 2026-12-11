
from src.pdf_loader import load_pdf
from src.text_splitter import split_documents
from src.vector_store import create_vector_store


def ingest_pdf(pdf_path):
    documents = load_pdf(pdf_path)
    chunks = split_documents(documents)
    vector_store = create_vector_store(chunks)

    return vector_store


def retrieve_context(vector_store, question, k=3):
    results = vector_store.similarity_search(question, k=k)

    context = "\n\n".join(
        document.page_content for document in results
    )

    sources = []

    for document in results:
        sources.append({
            "page": document.metadata.get("page", "Unknown"),
            "source": document.metadata.get("source", "Unknown"),
            "content": document.page_content
        })

    return context, sources

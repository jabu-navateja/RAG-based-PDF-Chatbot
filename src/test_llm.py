
from src.rag_pipeline import ingest_pdf, retrieve_context
from src.llm import generate_answer


def main():
    pdf_path = "data/Sample.pdf"

    vector_store = ingest_pdf(pdf_path)

    question = "What are the technical skills?"

    context, sources = retrieve_context(vector_store, question, k=3)

    answer = generate_answer(question, context)

    print("\n" + "=" * 60)
    print("RAG-BASED PDF CHATBOT")
    print("=" * 60)

    print("\nQuestion:")
    print(question)

    print("\nAnswer:")
    print(answer)

    print("\nSources:")
    print("-" * 60)

    if sources:
        for source in sources:
            print("PDF File:", source["source"])
            print("Page Number:", source["page"])
            print("Relevant Content:")
            print(source["content"])
            print("-" * 60)
    else:
        print("No sources found.")

    print("\nExecution completed successfully.")


if __name__ == "__main__":
    main()


import gradio as gr
from src.rag_pipeline import ingest_pdf, retrieve_context
from src.llm import generate_answer

vector_store = None

def upload_pdf(file):
    global vector_store

    if file is None:
        return "Please upload a PDF."

    vector_store = ingest_pdf(file.name)

    return "PDF uploaded and processed successfully!"

def chat(message, history):
    if vector_store is None:
        return "Please upload a PDF first."

    context = retrieve_context(vector_store, message)
    answer = generate_answer(message, context)

    return answer

with gr.Blocks(title="RAG PDF Chatbot") as demo:
    gr.Markdown("# RAG-Based PDF Chatbot")
    gr.Markdown("Upload a PDF and ask questions about its content.")

    pdf_file = gr.File(
        label="Upload PDF",
        file_types=[".pdf"],
        type="filepath"
    )

    upload_status = gr.Textbox(label="Upload Status")

    pdf_file.change(
        upload_pdf,
        inputs=pdf_file,
        outputs=upload_status
    )

    chatbot = gr.ChatInterface(
        fn=chat,
        title="Chat with your PDF"
    )

demo.launch()

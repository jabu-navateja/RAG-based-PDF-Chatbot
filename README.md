# 🤖 RAG-Based PDF Chatbot

An AI-powered **Retrieval-Augmented Generation (RAG) PDF Chatbot** that allows users to upload PDF documents and ask questions about their content. The application retrieves relevant information from the uploaded document and generates context-aware answers using Google Gemini.

## 🚀 Features

- **PDF Upload:** Upload PDF documents for processing.
- **Text Extraction:** Extract content from PDF documents using PyPDF.
- **Text Chunking:** Split extracted text into manageable chunks using LangChain.
- **Semantic Embeddings:** Generate vector embeddings using Hugging Face.
- **Vector Database:** Store and retrieve document embeddings using ChromaDB.
- **Similarity Search:** Retrieve relevant document chunks based on user questions.
- **AI-Powered Responses:** Generate answers using Google Gemini.
- **Context-Aware Chat:** Answer questions based on the uploaded PDF content.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Gradio | User interface |
| LangChain | RAG pipeline |
| Google Gemini API | LLM response generation |
| Hugging Face | Text embeddings |
| ChromaDB | Vector database |
| PyPDF | PDF text extraction |
| Sentence Transformers | Embedding model |

## 🏗️ Project Architecture

```text
                PDF Upload
                    |
                    v
              PDF Extraction
                    |
                    v
               Text Splitting
                    |
                    v
             Text Embeddings
                    |
                    v
              ChromaDB Store
                    |
                    v
             User Question
                    |
                    v
             Similarity Search
                    |
                    v
            Relevant Context
                    |
                    v
              Google Gemini
                    |
                    v
              AI Generated
                  Answer
```

## 📂 Project Structure

```text
RAG-based-PDF-Chatbot/
│
├── data/
│   └── Sample.pdf
│
├── src/
│   ├── embeddings.py
│   ├── llm.py
│   ├── pdf_loader.py
│   ├── rag_pipeline.py
│   ├── text_splitter.py
│   ├── vector_store.py
│   ├── test_embeddings.py
│   ├── test_llm.py
│   ├── test_rag_pipeline.py
│   └── test_vector_store.py
│
├── vector_db/
│
├── app.py
├── config.py
├── requirements.txt
├── .env
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/jabu-navateja/RAG-based-PDF-Chatbot.git
```

### 2. Navigate to the Project

```bash
cd RAG-based-PDF-Chatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Google Gemini API

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_google_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 6. Run the Application

```bash
python app.py
```

Open the local URL displayed in your terminal to access the chatbot.

## 🔄 How It Works

1. The user uploads a PDF document.
2. The application extracts text from the PDF.
3. The extracted text is divided into smaller chunks.
4. Hugging Face generates embeddings for each chunk.
5. ChromaDB stores the embeddings.
6. The user asks a question about the PDF.
7. Similarity search retrieves relevant document chunks.
8. The retrieved context is passed to Google Gemini.
9. Gemini generates an answer based on the retrieved context.

## 🧠 RAG Pipeline

The project follows the Retrieval-Augmented Generation architecture:

- **Retrieval:** Finds relevant information from uploaded PDF documents.
- **Augmentation:** Adds retrieved document context to the user's question.
- **Generation:** Uses Google Gemini to generate a context-aware response.

## 🔮 Future Enhancements

- Support multiple PDF uploads.
- Display source page numbers with answers.
- Add conversation history.
- Improve document retrieval accuracy.
- Support additional document formats.
- Deploy the chatbot as a web application.

## 👨‍💻 Author

**Jabu Navateja**

B.Tech – Information Technology

GitHub: https://github.com/jabu-navateja

---

⭐ If you find this project useful, consider giving it a star!


from src.pdf_loader import load_pdf
from src.text_splitter import split_documents

documents = load_pdf("data/sample.pdf")

chunks = split_documents(documents)

print("Total Pages:", len(documents))
print("Total Chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}:")
    print(chunk.page_content)

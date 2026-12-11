
from src.pdf_loader import load_pdf

documents = load_pdf("data/sample.pdf")

print("Total Pages:", len(documents))
print("\nExtracted Text:")
print(documents[0].page_content)

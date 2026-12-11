
from src.embeddings import create_embeddings

embeddings = create_embeddings()

text = "Retrieval Augmented Generation is used in AI applications."

vector = embeddings.embed_query(text)

print("Vector dimensions:", len(vector))
print("First 5 values:", vector[:5])

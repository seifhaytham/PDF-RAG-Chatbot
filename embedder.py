# embedder.py
from sentence_transformers import SentenceTransformer
import chromadb
from storage import store_chunks

model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.Client()
collection = client.create_collection("pdf_chunks")

def embed_and_store(chunks: list[str], source: str = "unknown"):
    embeddings = model.encode(chunks).tolist()
    ids = [f"{source}_{i}" for i in range(len(chunks))]
    metadatas = [{"source": source} for _ in chunks]
    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=ids,
        metadatas=metadatas
    )
    store_chunks(chunks)
    print(f"Stored {len(chunks)} chunks from {source}")
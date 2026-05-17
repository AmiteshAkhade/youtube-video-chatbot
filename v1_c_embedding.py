import json
from sentence_transformers import SentenceTransformer
import chromadb

# Load chunks
with open("chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create ChromaDB client
client = chromadb.PersistentClient(path="chroma_db")

# Create collection
collection = client.get_or_create_collection(
    name="youtube_rag"
)

# Store embeddings
for chunk in chunks:

    embedding = model.encode(chunk["text"]).tolist()

    collection.add(
        ids=[str(chunk["chunk_id"])],
        embeddings=[embedding],
        documents=[chunk["text"]],
        metadatas=[{
            "video_id": chunk["video_id"],
            "start": chunk["start"],
            "end": chunk["end"]
        }]
    )

print("\nEmbeddings stored successfully!")

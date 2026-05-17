from sentence_transformers import SentenceTransformer
import chromadb
import json

# Load chunks
with open("chunks.json", "r", encoding="utf-8") as f:
    all_chunks = json.load(f)

# Embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# ChromaDB connection
client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_collection(
    name="youtube_rag"
)

# User query
query = input("Ask your question: ")

# Convert query to embedding
query_embedding = model.encode(query).tolist()

# Retrieve similar chunks
results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)

print("\nTop Results:\n")

for i, result_id in enumerate(results["ids"][0]):

    chunk_id = int(result_id)

    expanded_text = ""

    # Add last line from previous chunk
    if chunk_id > 0:

        prev_text = all_chunks[chunk_id - 1]["text"]

        prev_words = prev_text.split()

        expanded_text += " ".join(prev_words[-15:]) + " "

    # Add current chunk
    expanded_text += all_chunks[chunk_id]["text"] + " "

    # Add first line from next chunk
    if chunk_id < len(all_chunks) - 1:

        next_text = all_chunks[chunk_id + 1]["text"]

        next_words = next_text.split()

        expanded_text += " ".join(next_words[:15])

    # Print result
    print(f"Result {i+1}")
    print("-" * 50)

    print("Text:")
    print(expanded_text)

    print("\nMetadata:")
    print(results["metadatas"][0][i])

    print("\n")
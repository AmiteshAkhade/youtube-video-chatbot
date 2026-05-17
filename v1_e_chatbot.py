from sentence_transformers import SentenceTransformer
import chromadb
import json
import ollama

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

# Retrieve chunks
results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)

# Build context
context = ""

for result_id in results["ids"][0]:

    chunk_id = int(result_id)
    #previous chunnnk
    if chunk_id > 0:
        context += all_chunks[chunk_id - 1]["text"] + " "
    # Add current chunk

    context += all_chunks[chunk_id]["text"] + " "
    #next chunk
    if chunk_id < len(all_chunks) - 1:
        context += all_chunks[chunk_id + 1]["text"] + " "

# Create prompt
prompt = f"""
Answer the question using the provided context only.

Context:
{context}

Question:
{query}
"""

# Generate answer using Ollama
response = ollama.chat(
    model="llama3.2:latest",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

# Print answer
print("\nAnswer:\n")

print(response["message"]["content"])

# # Print relevant video sections
# print("\nRelevant Video Sections:\n")

# shown_chunks = set()

# for i, result_id in enumerate(results["ids"][0]):

#     chunk_id = int(result_id)

#     # Avoid duplicate printing
#     if chunk_id in shown_chunks:
#         continue

#     shown_chunks.add(chunk_id)

#     metadata = results["metadatas"][0][i]

#     start_time = int(metadata["start"])
#     end_time = int(metadata["end"])
#     video_id = metadata["video_id"]

#     youtube_link = (
#         f"https://www.youtube.com/watch?v={video_id}&t={start_time}s"
#     )

#     print(f"Result {i+1}")
#     print("-" * 50)

#     print(
#         f"This topic was discussed from "
#         f"{start_time}s to {end_time}s in the video."
#     )

#     print(f"\nWatch Here:\n{youtube_link}")

#     print("\n")
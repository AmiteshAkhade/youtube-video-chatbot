import json

# Load transcript JSON
with open("transcript.json", "r", encoding="utf-8") as f:
    transcript_data = json.load(f)

chunk_size = 5   # combine every 5 subtitle lines

chunks = []

for i in range(0, len(transcript_data), chunk_size):

    group = transcript_data[i:i + chunk_size]

    combined_text = " ".join(
        item["translated_text"] for item in group
    )

    chunk = {
        "chunk_id": i // chunk_size,
        "video_id": group[0]["video_id"],
        "start": group[0]["start"],
        "end": group[-1]["end"],
        "text": combined_text
    }

    chunks.append(chunk)

# Print first 3 chunks
for chunk in chunks[:10]:
    print("\n")
    print(chunk)

# Save chunks
with open("chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False, indent=4)

print("\nChunks created successfully!")
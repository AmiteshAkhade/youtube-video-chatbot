from youtube_transcript_api import YouTubeTranscriptApi
from deep_translator import GoogleTranslator
import json

# Create API object
api = YouTubeTranscriptApi()

# YouTube video ID
video_id = "D1eL1EnxXXQ"

# Fetch Hindi transcript
transcript = api.fetch(video_id, languages=['hi'])

# Store cleaned transcript
cleaned_data = []

for item in transcript:

    # Translate Hindi to English
    translated_text = GoogleTranslator(
        source='auto',
        target='en'
    ).translate(item.text)

    chunk = {
        "video_id": video_id,
        "start": item.start,
        "end": item.start + item.duration,
        "original_text": item.text,
        "translated_text": translated_text
    }

    cleaned_data.append(chunk)

# Print first 5 chunks
for chunk in cleaned_data[:5]:
    print(chunk)

# Save transcript to JSON
with open("transcript.json", "w", encoding="utf-8") as f:
    json.dump(cleaned_data, f, ensure_ascii=False, indent=4)

print("\nTranscript translated and saved successfully!")
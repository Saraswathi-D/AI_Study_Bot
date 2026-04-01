import youtube_processor

url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ" # Rick Astley - Never Gonna Give You Up (captions usually available)
result = youtube_processor.get_youtube_transcript(url)

if result['status'] == 'success':
    print(f"Success! Video ID: {result['video_id']}")
    print(f"Transcript Preview: {result['transcript'][:200]}...")
else:
    print(f"Error: {result['message']}")

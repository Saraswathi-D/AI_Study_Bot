try:
    from youtube_transcript_api import YouTubeTranscriptApi
    
    video_id = 'dQw4w9WgXcQ'
    print(f"Testing video: {video_id}")
    
    # Try the standard way
    transcript = YouTubeTranscriptApi.get_transcript(video_id)
    print("Standard method success!")
    print(f"Preview: {transcript[0]['text']}")
    
except Exception as e:
    print(f"Error occurred: {type(e).__name__}: {e}")
    # Try searching for methods
    import youtube_transcript_api
    print(f"Module members: {[m for m in dir(youtube_transcript_api) if not m.startswith('_')]}")
    if hasattr(youtube_transcript_api, 'YouTubeTranscriptApi'):
        print(f"Class members: {[m for m in dir(youtube_transcript_api.YouTubeTranscriptApi) if not m.startswith('_')]}")

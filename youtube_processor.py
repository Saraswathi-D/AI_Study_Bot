import re
from youtube_transcript_api import YouTubeTranscriptApi

def extract_video_id(url):
    """
    Extract the video ID from a YouTube URL.
    Handles various formats:
    - https://www.youtube.com/watch?v=VIDEO_ID
    - https://youtu.be/VIDEO_ID
    - https://www.youtube.com/embed/VIDEO_ID
    """
    regex = r'(?:youtube\.com\/(?:[^\/]+\/.+\/|(?:v|e(?:mbed)?)\/|.*[?&]v=)|youtu\.be\/)([^"&?\/\s]{11})'
    match = re.search(regex, url)
    return match.group(1) if match else None

def get_youtube_transcript(url):
    """
    Extract the transcript from a YouTube video URL.
    Returns the full transcript as a single string.
    """
    video_id = extract_video_id(url)
    if not video_id:
        return {"status": "error", "message": "Invalid YouTube URL"}

    try:
        # Instantiate the API class
        api = YouTubeTranscriptApi()
        # In this environment, the method is 'fetch' and it returns objects with a .text attribute
        transcript_list = api.fetch(video_id)
        # Merge transcript text into one clean string
        full_transcript = " ".join([entry.text for entry in transcript_list])
        return {"status": "success", "transcript": full_transcript, "video_id": video_id}
    except Exception as e:
        return {"status": "error", "message": f"Could not retrieve transcript: {str(e)}"}

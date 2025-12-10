from pytube import YouTube

def fetch_video(url: str):
    """
    Task 1: Fetch YouTube video object from URL.
    """
    try:
        yt = YouTube(url)
        print(f"\nTitle : {yt.title}")
        print(f"Author: {yt.author}")
        print(f"Views : {yt.views}")
        return yt
    except Exception as e:
        print("❌ Error: Could not fetch video. Check the URL or your internet connection.")
        print("Details:", e)
        return None

from task1_fetch_video import fetch_video
from task2_list_streams import list_streams
from task3_download_video import download_stream

def main():
    print("=== YouTube Video Downloader ===")

    # Step 1: Take URL input
    url = input("Enter YouTube video URL: ").strip()

    # Task 1: Fetch video
    yt = fetch_video(url)
    if yt is None:
        return

    # Task 2: List streams
    streams = list_streams(yt)
    if not streams:
        return

    # Ask user to choose a stream
    try:
        choice = int(input("\nEnter the option number to download: "))
        if choice < 1 or choice > len(streams):
            print("❌ Invalid choice.")
            return
    except ValueError:
        print("❌ Please enter a valid number.")
        return

    selected_stream = streams[choice - 1]

    # Task 3: Download selected stream
    download_stream(selected_stream)


if __name__ == "__main__":
    main()

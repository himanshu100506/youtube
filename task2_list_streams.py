def list_streams(yt):
    """
    Task 2: List available video streams and return them.
    """
    # Only progressive mp4 streams (video + audio)
    streams = yt.streams.filter(progressive=True, file_extension="mp4").order_by("resolution").desc()

    if not streams:
        print("❌ No downloadable (progressive mp4) streams found.")
        return []

    print("\nAvailable resolutions:")
    for i, stream in enumerate(streams, start=1):
        size_mb = stream.filesize / (1024 * 1024)
        print(f"{i}. {stream.resolution} - approx {size_mb:.2f} MB")

    return streams

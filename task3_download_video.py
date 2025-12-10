import os

def download_stream(selected_stream, download_folder: str = "downloads"):
    """
    Task 3: Download the selected stream into a folder.
    """
    os.makedirs(download_folder, exist_ok=True)

    print("\n⬇️ Downloading... Please wait...")
    try:
        out_file = selected_stream.download(output_path=download_folder)
        print("✅ Download complete!")
        print("Saved to:", os.path.abspath(out_file))
    except Exception as e:
        print("❌ Error during download.")
        print("Details:", e)

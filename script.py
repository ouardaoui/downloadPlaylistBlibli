import yt_dlp
import os

def download_bilibili_playlist(url, output_path="downloads"):
    """
    Downloads all videos from a Bilibili playlist.
    
    Args:
        url (str): Bilibili playlist URL (e.g., https://www.bilibili.com/video/BV12F46eJErb)
        output_path (str): Folder to save videos (default: "downloads")
    """
    if not os.path.exists(output_path):
        os.makedirs(output_path)

    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',  # Best quality available
        'outtmpl': os.path.join(output_path, '%(playlist_title)s - %(title)s.%(ext)s'),
        'quiet': False,
        'no_warnings': False,
        'extract_flat': False,  # Required for Bilibili playlists
        'ignore_no_formats_error': False,
        'playlist': True,  # Force playlist download
        'playlist_items': '1-100',  # Adjust range if needed (e.g., '1-50')
        # 'cookies': 'cookies.txt',  # Uncomment if login is required
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            print(f"\n✅ Downloaded {info.get('playlist_count', 0)} videos from playlist: {info.get('title', 'Unknown')}")
    except Exception as e:
        print(f"\n❌ Error downloading playlist: {e}")

if __name__ == "__main__":
    playlist_url = input("Enter Bilibili playlist URL: ")
    download_bilibili_playlist(playlist_url)

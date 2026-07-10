"""
YouTube MP3 Downloader
Downloads audio from YouTube videos and converts to MP3 format.

Requirements:
    pip install yt-dlp

You also need ffmpeg installed on your system:
    - Windows: download from https://ffmpeg.org/download.html and add to PATH
    - Or install via: winget install ffmpeg
"""

import sys
import os
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    print("yt-dlp is not installed. Install it with:")
    print("  pip install yt-dlp")
    sys.exit(1)


def download_mp3(url: str, output_dir: str = "downloads") -> None:
    """Download a YouTube video as MP3.

    Args:
        url: YouTube video URL.
        output_dir: Directory to save the MP3 file.
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    ydl_opts = {
        "format": "bestaudio/best",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
        "outtmpl": str(output_path / "%(title)s.%(ext)s"),
        "noplaylist": True,
        # Use all available JS runtimes
        "js_runtimes": {"deno": {}, "nodejs": {}, "phantomjs": {}},
        # Use mobile client as fallback (less restrictive)
        "extractor_args": {"youtube": {"player_client": ["mweb", "android"]}},
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading: {url}")
            info = ydl.extract_info(url, download=True)
            title = info.get("title", "Unknown")
            print(f"Done! Saved: {title}.mp3")
    except yt_dlp.utils.DownloadError as e:
        print(f"Download error: {e}")
        sys.exit(1)


def main():
    if len(sys.argv) < 2:
        print("Usage: python youtube_mp3_downloader.py <youtube_url> [output_dir]")
        print()
        print("Examples:")
        print('  python youtube_mp3_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"')
        print('  python youtube_mp3_downloader.py "https://youtu.be/dQw4w9WgXcQ" my_music')
        sys.exit(1)

    url = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "downloads"

    download_mp3(url, output_dir)


if __name__ == "__main__":
    main()

# YouTube MP3 Downloader

A simple Python command-line tool that downloads audio from YouTube videos and saves them as MP3 files.

## Features

- Download audio from any YouTube video URL
- Converts to MP3 format at 192kbps quality
- Custom output directory support
- Supports multiple YouTube URL formats (full URL, short URL)

## Requirements

- Python 3.11+
- [ffmpeg](https://ffmpeg.org/download.html) installed and available in PATH
- A JavaScript runtime (deno or Node.js) for YouTube signature decryption

## Installation

1. Clone this repository:

```bash
git clone https://github.com/your-username/youtube-mp3-downloader.git
cd youtube-mp3-downloader
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Install ffmpeg (if not already installed):

- **Ubuntu/Debian:** `sudo apt install ffmpeg`
- **Windows:** `winget install ffmpeg`
- **macOS:** `brew install ffmpeg`

4. Install a JavaScript runtime:

- **Deno (recommended):** `curl -fsSL https://deno.land/install.sh | sh`
- **Node.js:** `sudo apt install nodejs` or download from [nodejs.org](https://nodejs.org)

## Usage

```bash
python youtube_mp3_downloader.py <youtube_url> [output_directory]
```

### Examples

Download to the default `downloads/` folder:

```bash
python youtube_mp3_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

Download to a custom folder:

```bash
python youtube_mp3_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" my_music
```

## License

MIT

## Author

Peter Valencic

# Shrutiq

A simple CLI music downloader for Linux. Paste a YouTube link, get an MP3.

## Features
- Downloads audio as MP3 (192K quality)
- Embeds thumbnail and metadata automatically
- Auto-checks and installs yt-dlp and ffmpeg if missing
- Saves to `Shrutiq_Downloads/` folder

## Requirements
- Python 3.10+
- Linux (uses apt for dependency installation)

## Usage
```bash
python shrutiq.py
```
Then paste any YouTube link when prompted.

## Built With
- Python
- yt-dlp
- ffmpeg

import os
import eyed3
import yt_dlp
import argparse
from urllib.parse import urlparse, parse_qs

def sanitize_youtube_link(link: str):
    return f"https://www.youtube.com/watch?v={parse_qs(urlparse(link).query)['v'][0]}"

class NoLog:
    def debug(self, msg):
        pass

    def info(self, msg):
        pass

    def warning(self, msg):
        pass

    def error(self, msg):
        pass

# Argument parser
parser = argparse.ArgumentParser(prog='downloader.py', description="Youtube Downloader to MP3 with Metadata")
parser.add_argument('--link', required=True, help="youtube link")
parser.add_argument('--title', required=True, help="music title")
parser.add_argument('--album', required=True, help="music album")
parser.add_argument('--artist', required=True, help="music artist")
parser.add_argument('--album_artist', required=True, help="music album artist")
parser.add_argument('--destination', required=True, help="destination folder to create author and album folder, and save file")
args = parser.parse_args()

# Download music
ydl_opts = {
    'logger': NoLog(),
    'format': 'mp3/bestaudio/best',     # Choose the best MP3 audio
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',    # Using FFMPEG to convert result file
        'preferredcodec': 'mp3',        # Convert the result file to MP3
    }]
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(sanitize_youtube_link(args.link), download=True)
    filename = os.path.basename(ydl.sanitize_info(info)['requested_downloads'][0]['filepath'])

# Updating metadata
os.rename(filename, f"{args.title}.mp3")
mp3 = eyed3.load(f"{args.title}.mp3")
mp3.tag.title = args.title
mp3.tag.artist = args.artist
mp3.tag.album = args.album
mp3.tag.album_artist = args.album_artist
mp3.tag.save()

# Save file to the right place
os.makedirs(f"{args.destination}/{args.artist}/{args.album}", exist_ok=True)
os.replace(f"{args.title}.mp3", f"{args.destination}/{args.artist}/{args.album}/{args.title}.mp3")

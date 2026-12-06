from .download import fetch_video
from yt_dlp import DownloadError
import argparse
import sys

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    args = parser.parse_args()
    try:
        fetch_video(args.url)
    except DownloadError:
        sys.exit(1)

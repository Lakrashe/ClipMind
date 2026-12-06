# ClipMind

ClipMind is a local command-line tool that turns online videos into searchable knowledge. Give it a video URL and it downloads the audio and stores the video's metadata, ready to be transcribed, summarised and searched — all on your own machine.

> **Status:** early development. Phase 1 (audio and metadata acquisition) works. Transcription, summaries and search are in progress.

## Features

- Download the audio of a video from a URL (YouTube and other sites supported by [yt-dlp](https://github.com/yt-dlp/yt-dlp))
- Save a clean set of metadata for each video (title, channel, duration, upload date, language, link)
- Skip videos that have already been processed
- Clear error message when a URL is invalid or unsupported

## Requirements

- Python 3.14
- [uv](https://docs.astral.sh/uv/)
- [ffmpeg](https://ffmpeg.org/) installed and available on your `PATH`

On Windows, ffmpeg can be installed with:

```
winget install --id Gyan.FFmpeg -e
```

Check it works with `ffmpeg -version`.

## Installation

Clone the repository, then from the project folder run:

```
uv sync
```

This creates the virtual environment and installs all Python dependencies.

## Usage

```
uv run clipmind "https://www.youtube.com/watch?v=jNQXAC9IVRw"
```

Keep the URL in quotes: URLs often contain `&`, which the shell would otherwise interpret.

## Output

Each video gets its own folder, named after its ID:

```
data/
└── ySPD60VySFA/
    ├── audio.m4a
    └── metadata.json
```

`metadata.json` contains the selected metadata fields plus the path to the audio file.

## Project structure

```
src/clipmind/
├── __init__.py    # command-line entry point
└── download.py    # phase 1: audio and metadata acquisition
```

## Author

Nawfal Lakrakche

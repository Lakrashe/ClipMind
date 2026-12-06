import json
from pathlib import Path
import yt_dlp

DATA_DIR = Path("data")
#Function to download the metadata of a YouTube video given its URL and return it as a dictionary."
def _read_data(url):
    #Field interested in having
    METADATA_FIELDS = ["id","title","channel","duration","upload_date","webpage_url","language"]
    FILTERED_DATA = {}
    ydl_opts = {
        'quiet' : True,
        'no_warnings': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        read_info = ydl.extract_info(url, download=False)
        "Sanitize the extracted information to ensure it is in a consistent format."
        read_data = ydl.sanitize_info(read_info)
    for field in METADATA_FIELDS:
        if field in read_data:
            FILTERED_DATA[field] = read_data[field]
    return FILTERED_DATA


def _save_data(data):
    folder_data = DATA_DIR
    target_path = folder_data / data["id"]
    target_path.mkdir(parents=True,exist_ok=True)
    with open(target_path / "metadata.json", "w", encoding="utf-8") as file:
        json.dump(data,file,indent=4,ensure_ascii=False)

    return target_path 

def _already_exists(video_id):
    data_dir = DATA_DIR
    path = data_dir / video_id / "audio.m4a"
    if path.is_file():
        return True
    return False

def _download_audio(url,target_path):
    ydl_opts = {
        'format' : 'm4a/bestaudio/best',
        'outtmpl' : str(target_path / 'audio.%(ext)s'),
        'quiet' : True,
        'no_warnings': True,
        'postprocessors': [{
            'key' : 'FFmpegExtractAudio',
            'preferredcodec': 'm4a',
        }]
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        error_code = ydl.download([url])
    if error_code != 0:
        raise RuntimeError(f"Error in downlaoding video {url}")
    return target_path / "audio.m4a"


def fetch_video(url):
    data = _read_data(url)
    target_path = DATA_DIR / data["id"]
    if _already_exists(data["id"]):
        print("Audio already downloaded")
        return target_path / "audio.m4a"
    else:
        new_path = _download_audio(url,target_path)
        data["audio_path"] = str(new_path)
        _save_data(data)
        return new_path



if __name__ == "__main__":
    url = "https://www.youtube.com/watch?v=jB7dhzsucMs"
    print(fetch_video(url))

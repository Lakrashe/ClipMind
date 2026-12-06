import json
from pathlib import Path
import yt_dlp

DATA_DIR = Path("data")
#Function to download the metadata of a YouTube video given its URL and return it as a dictionary."
def _read_data(url):
    #Field interested in having
    METADATA_FIELDS = ["id","title","channel","duration","upload_date","webpage_url","language"]
    FILTERED_DATA = {}
    ydl_opts = {}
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
    path = data_dir / video_id / "metadata.json"
    if path.is_file():
        return True
    return False




"Downloads the metadata of a YouTube video given its URL and returns it as a dictionary."
if __name__ == "__main__":
    data = _read_data("https://www.youtube.com/watch?v=ySPD60VySFA")
    _save_data(data)
    print(_already_exists(data["id"]))

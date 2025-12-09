import os
import requests
import py7zr

def download_file(url: str, filename: str) -> None:
    if os.path.exists(filename):
        return

    print(f"Downloading {url} to {filename}...")
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        with open(filename, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
    except Exception as e:
        if os.path.exists(filename):
            os.remove(filename)
        raise e

def extract_7z(archive_path: str, extract_to: str) -> None:
    print(f"Extracting {archive_path} to {extract_to}...")
    with py7zr.SevenZipFile(archive_path, mode='r') as z:
        z.extractall(path=extract_to)

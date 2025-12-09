import os
import pandas as pd
from .utils import download_file, extract_7z

class ClothoDataset:
    BASE_URL = "https://zenodo.org/records/3490684/files/"
    AUDIO_ARCHIVE = "clotho_audio_development.7z"
    CAPTIONS_FILE = "clotho_captions_development.csv"
    
    def __init__(self, data_dir: str = "clotho_data"):
        self.data_dir = data_dir
        self.extract_dir = os.path.join(data_dir, "development")
        self.captions_path = os.path.join(data_dir, self.CAPTIONS_FILE)
        self.audio_archive_path = os.path.join(data_dir, self.AUDIO_ARCHIVE)
        
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)

    def download_captions(self):
        url = f"{self.BASE_URL}{self.CAPTIONS_FILE}?download=1"
        download_file(url, self.captions_path)

    def download_audio(self):
        url = f"{self.BASE_URL}{self.AUDIO_ARCHIVE}?download=1"
        download_file(url, self.audio_archive_path)

    def extract_audio(self):
        if os.path.exists(self.extract_dir) and len(os.listdir(self.extract_dir)) > 0:
            return

        if os.path.exists(self.audio_archive_path):
            extract_7z(self.audio_archive_path, self.data_dir)

    def load_data(self) -> pd.DataFrame:
        if not os.path.exists(self.captions_path):
            self.download_captions()
        return pd.read_csv(self.captions_path)

    def get_audio_path(self, filename: str) -> str:
        path = os.path.join(self.extract_dir, filename)
        if os.path.exists(path):
            return path
        
        path = os.path.join(self.data_dir, filename)
        if os.path.exists(path):
            return path
            
        return None

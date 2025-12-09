import os
import weave
from weave import Content
from typing import Annotated
from dotenv import load_dotenv
from .dataset import ClothoDataset

load_dotenv()

class AudioAgent:
    def __init__(self, name: str = "ClothoAgent"):
        self.name = name

    @weave.op
    def process_audio(self, audio_path: Annotated[str, Content]) -> str:
        print(f"Agent {self.name} listening to: {audio_path}")
        # Simulation of audio processing
        return "Audio processed. Content recognized as environmental sound."

def run_agent():
    weave.init("clotho-voice-agent")
    
    ds = ClothoDataset()
    ds.download_captions()
    ds.download_audio()
    ds.extract_audio()
    
    df = ds.load_data()
    agent = AudioAgent()
    
    print("Running agent on Clotho dataset...")
    # Limit to 5 samples for demo
    for _, row in df.head(5).iterrows():
        file_name = row['file_name']
        audio_path = ds.get_audio_path(file_name)
        
        if audio_path:
            result = agent.process_audio(audio_path)
            print(f"File: {file_name} -> {result}")
        else:
            print(f"File {file_name} not found.")

if __name__ == "__main__":
    run_agent()

# Weave Audio Project

This repository demonstrates using [Weave](https://wandb.ai/site/weave) to log and version audio data and traces from an AI agent. It uses the [Clotho V2.1](https://zenodo.org/records/3490684) audio captioning dataset.

## Structure

- `src/`: Source code.
  - `audio_agent.py`: An AI agent that processes Clotho audio files and logs traces to Weave.
  - `dataset.py`: Handles downloading and extracting the Clotho dataset from Zenodo.
  - `utils.py`: General utility functions for file operations.
- `clotho_data/`: Directory where the dataset is downloaded (ignored by git).

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <repo_url>
    cd <repo_name>
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up Weave:**
    Log in to your Weights & Biases account:
    ```bash
    wandb login
    ```

## Usage

Run the audio agent. This command will:
1. Automatically download the Clotho dataset (audio and captions) if not present.
2. Initialize a Weave project (`clotho-voice-agent`).
3. Run the agent on a sample of files, logging the inputs (audio) and outputs to Weave.

```bash
python -m src.audio_agent
```

View your traces and audio artifacts in the Weave dashboard URL printed in the console.

## License
MIT

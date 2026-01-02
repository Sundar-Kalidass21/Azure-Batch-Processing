from pathlib import Path

def ensure_output_dir(file_path: str):
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)

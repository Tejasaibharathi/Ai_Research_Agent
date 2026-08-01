
from pathlib import Path
from datetime import datetime

def ensure_directory(path: str):
    Path(path).mkdir(parents=True, exist_ok=True)

def current_timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def sanitize_filename(name: str) -> str:
    invalid = '\\/:*?"<>|'
    for ch in invalid:
        name = name.replace(ch, "_")
    return name.strip().replace(" ", "_")

from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

COMFY_URL = os.getenv("COMFY_URL", "http://127.0.0.1:8188")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434")

OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", r"D:\AI-OUTPUTS"))
MODEL_DIR = Path(os.getenv("MODEL_DIR", r"D:\AI-MODELS"))

CAPTION_DIR = OUTPUT_DIR / "captions"
IMAGE_DIR = OUTPUT_DIR / "images"
VIDEO_DIR = OUTPUT_DIR / "videos"
REEL_DIR = OUTPUT_DIR / "reels"

CAPTION_DIR.mkdir(parents=True, exist_ok=True)
IMAGE_DIR.mkdir(parents=True, exist_ok=True)
VIDEO_DIR.mkdir(parents=True, exist_ok=True)
REEL_DIR.mkdir(parents=True, exist_ok=True)
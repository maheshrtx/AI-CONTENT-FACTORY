import requests

from config import OLLAMA_URL
from config import CAPTION_DIR
from utils.logger import log

MODEL = "qwen3:8b"


def generate_captions(topic, count=10):

    prompt = f"""
Generate exactly {count} Instagram captions.

Topic:
{topic}

Rules:
- One caption per line
- No numbering
- No emojis
- No hashtags
- Maximum 18 words
- Short
- Punchy
- Modern
- Cynical
"""

    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_predict": 800,
                "temperature": 0.8
            }
        },
        timeout=600
    )

    response.raise_for_status()

    result = response.json()["response"]

    captions = []

    for line in result.splitlines():
        line = line.strip()

        if line:
            captions.append(line)

    log.info(f"Generated {len(captions)} captions")

    for i, caption in enumerate(captions, start=1):
        file = CAPTION_DIR / f"{i:03}.txt"

        with open(file, "w", encoding="utf-8") as f:
            f.write(caption)

    log.info("Finished.")
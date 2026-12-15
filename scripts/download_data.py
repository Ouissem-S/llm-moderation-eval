"""Download the MLMA hate speech dataset (English, French, Arabic) from Hugging Face.

Source: Ousidhoum et al., "Multilingual and Multi-Aspect Hate Speech Analysis", EMNLP 2019.
License: MIT. https://huggingface.co/datasets/nedjmaou/MLMA_hate_speech
"""
from pathlib import Path
from urllib.request import urlretrieve

BASE_URL = "https://huggingface.co/datasets/nedjmaou/MLMA_hate_speech/resolve/main"
FILES = ["en_dataset.csv", "fr_dataset.csv", "ar_dataset.csv"]

# Project folder = one level up from scripts/, so this works from anywhere
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    for name in FILES:
        dest = RAW_DIR / name
        if dest.exists():
            print(f"[skip] {name} already downloaded")
            continue
        print(f"[get]  {name} ...")
        urlretrieve(f"{BASE_URL}/{name}", dest)

    print(f"Done. Files are in {RAW_DIR}")

if __name__ == "__main__":
    main()
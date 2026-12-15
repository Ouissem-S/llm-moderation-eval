"""Pick a random sample of tweets per language and create the labelling sheet.

Usage:
    python3 scripts/make_sample.py --per-language 70 --seed 42

Output: data/sample.csv with empty my_label, my_target and notes columns
to fill in by hand (Excel or Google Sheets, then save as CSV UTF-8).
"""
import argparse
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
FILES = {"en": "en_dataset.csv", "fr": "fr_dataset.csv", "ar": "ar_dataset.csv"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--per-language", type=int, default=70)
    parser.add_argument("--seed", type=int, default=42)  # same seed = same sample every time
    args = parser.parse_args()

    frames = []
    for lang, filename in FILES.items():
        df = pd.read_csv(RAW / filename)
        df = df.sample(n=min(args.per_language, len(df)), random_state=args.seed)
        df["language"] = lang
        frames.append(df)

    sample = pd.concat(frames, ignore_index=True)

    # Rename the dataset's columns so it's clear they're the original annotators' labels
    sample = sample.rename(columns={
        "sentiment": "dataset_label",
        "target": "dataset_target",
        "group": "dataset_group",
    })

    # Shuffle so languages are mixed (avoids labelling one language while tired)
    sample = sample.sample(frac=1, random_state=args.seed).reset_index(drop=True)
    sample.insert(0, "id", range(1, len(sample) + 1))

    sample = sample[["id", "language", "tweet", "dataset_label", "dataset_target", "dataset_group"]]
    sample["my_label"] = ""
    sample["my_target"] = ""
    sample["notes"] = ""

    out = ROOT / "data" / "sample.csv"
    sample.to_csv(out, index=False, encoding="utf-8-sig")  # utf-8-sig so Excel shows Arabic correctly
    print(f"Wrote {len(sample)} tweets to {out}")

if __name__ == "__main__":
    main()
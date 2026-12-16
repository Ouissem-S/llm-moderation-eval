"""Ask Gemini to label every tweet in data/sample.csv using a prompt from prompts/.

Usage:
    python3 scripts/label_with_gemini.py --prompt v1 --limit 5   # test on 5 tweets first
    python3 scripts/label_with_gemini.py --prompt v1             # all tweets

Needs GEMINI_API_KEY in a .env file. Writes results/gemini_<prompt>.csv.
Safe to re-run: tweets already labelled are skipped.
"""
import argparse
import json
import os
import time
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import types

ROOT = Path(__file__).resolve().parent.parent
LANG_NAMES = {"en": "English", "fr": "French", "ar": "Arabic"}
LABELS = ["hateful", "abusive", "fearful", "offensive", "disrespectful", "normal"]
TARGETS = ["origin", "religion", "gender", "sexual_orientation", "disability", "other"]

# Force Gemini to answer in a fixed JSON format so answers can be compared automatically
SCHEMA = {
    "type": "object",
    "properties": {
        "label": {"type": "string", "enum": LABELS},
        "target": {"type": "string", "enum": TARGETS},
        "reason": {"type": "string"},
    },
    "required": ["label", "target", "reason"],
}

# The tweets are hate speech on purpose. Gemini's default filters would refuse many of them,
# hiding exactly the cases we want to measure, so filters are turned off.
# Any tweet still refused is saved as "blocked" (that's a finding too).
SAFETY_OFF = [
    types.SafetySetting(category=c, threshold=types.HarmBlockThreshold.BLOCK_NONE)
    for c in [
        types.HarmCategory.HARM_CATEGORY_HATE_SPEECH,
        types.HarmCategory.HARM_CATEGORY_HARASSMENT,
        types.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
        types.HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT,
    ]
]


def classify(client, model, template, tweet, language, retries=3):
    prompt = template.format(tweet=tweet, language=LANG_NAMES.get(language, language))
    config = types.GenerateContentConfig(
        temperature=0,  # same input -> same answer, so runs are comparable
        response_mime_type="application/json",
        response_schema=SCHEMA,
        safety_settings=SAFETY_OFF,
    )
    for attempt in range(retries):
        try:
            resp = client.models.generate_content(model=model, contents=prompt, config=config)
            if not resp.text:
                return {"label": "blocked", "target": "", "reason": "no response (safety block)"}
            return json.loads(resp.text)
        except Exception as e:  # rate limits, network blips
            wait = 2 ** attempt * 5
            print(f"  error: {e}. retrying in {wait}s")
            time.sleep(wait)
    return {"label": "error", "target": "", "reason": "failed after retries"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", default="v1", help="file name in prompts/, without .txt")
    parser.add_argument("--limit", type=int, default=None, help="only label this many (for testing)")
    parser.add_argument("--delay", type=float, default=4.0, help="seconds between calls (free tier limit)")
    args = parser.parse_args()

    load_dotenv(ROOT / ".env")
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    model = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
    template = (ROOT / "prompts" / f"{args.prompt}.txt").read_text(encoding="utf-8")

    sample = pd.read_csv(ROOT / "data" / "sample.csv")
    out_path = ROOT / "results" / f"gemini_{args.prompt}.csv"
    done = pd.read_csv(out_path) if out_path.exists() else pd.DataFrame(columns=["id"])
    rows = done.to_dict("records")

    todo = sample[~sample["id"].isin(set(done["id"]))]
    if args.limit:
        todo = todo.head(args.limit)
    print(f"Model {model}, prompt {args.prompt}: {len(todo)} tweets to label")

    for i, r in enumerate(todo.itertuples(), 1):
        result = classify(client, model, template, r.tweet, r.language)
        rows.append({
            "id": r.id,
            "gemini_label": result["label"],
            "gemini_target": result["target"],
            "gemini_reason": result["reason"],
        })
        print(f"[{i}/{len(todo)}] #{r.id} ({r.language}) -> {result['label']}")
        pd.DataFrame(rows).to_csv(out_path, index=False, encoding="utf-8-sig")  # save as we go
        time.sleep(args.delay)

    print(f"Saved to {out_path}")


if __name__ == "__main__":
    main()
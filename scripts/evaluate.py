"""Compare my labels, Gemini's labels and the original dataset labels.

Usage:
    python3 scripts/evaluate.py --prompt v1

Reads data/sample.csv (with my_label filled in) and results/gemini_<prompt>.csv.
Writes to results/:
    report_<prompt>.md          headline numbers, overall and per language
    combined_<prompt>.csv       one row per tweet with all labels and match flags (for Tableau / Power BI / Excel)
    disagreements_<prompt>.csv  only the tweets where Gemini and I disagree, for manual review
"""
import argparse
from pathlib import Path

import pandas as pd
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
LABELS = ["hateful", "abusive", "fearful", "offensive", "disrespectful", "normal"]
LANGS = {"en": "English", "fr": "French", "ar": "Arabic"}


def matches_dataset(label, dataset_label):
    """The dataset can give several labels joined by '_', e.g. 'abusive_hateful'.
    Count a match if our label is one of them."""
    return isinstance(dataset_label, str) and label in dataset_label.split("_")


def load(prompt):
    sample = pd.read_csv(ROOT / "data" / "sample.csv")
    gemini = pd.read_csv(RES / f"gemini_{prompt}.csv")
    df = sample.merge(gemini, on="id", how="inner")
    for c in ["my_label", "gemini_label", "my_target", "gemini_target"]:
        df[c] = df[c].astype(str).str.strip().str.lower()
    df = df[df["my_label"].isin(LABELS)]  # only tweets I've actually labelled
    if df.empty:
        raise SystemExit("No labelled tweets found. Fill in my_label in data/sample.csv first.")

    df["language_name"] = df["language"].map(LANGS)
    df["agree"] = df["my_label"] == df["gemini_label"]
    df["target_agree"] = df["my_target"] == df["gemini_target"]
    df["me_vs_dataset"] = [matches_dataset(a, b) for a, b in zip(df["my_label"], df["dataset_label"])]
    df["gemini_vs_dataset"] = [matches_dataset(a, b) for a, b in zip(df["gemini_label"], df["dataset_label"])]
    # The worst error for a moderation team: harmful content the model let through
    df["missed_harm"] = (df["my_label"] != "normal") & (df["gemini_label"] == "normal")
    df["missed_hateful"] = (df["my_label"] == "hateful") & (df["gemini_label"] != "hateful")
    return df


def summary(d):
    harmful = (d["my_label"] != "normal").sum()
    hateful = (d["my_label"] == "hateful").sum()
    valid = d[d["gemini_label"].isin(LABELS)]
    return {
        "tweets": len(d),
        "agreement (me vs Gemini)": f"{d['agree'].mean():.0%}",
        "Cohen's kappa": f"{cohen_kappa_score(valid['my_label'], valid['gemini_label']):.2f}" if len(valid) > 1 else "n/a",
        "me vs dataset": f"{d['me_vs_dataset'].mean():.0%}",
        "Gemini vs dataset": f"{d['gemini_vs_dataset'].mean():.0%}",
        "hateful tweets Gemini didn't call hateful": f"{d['missed_hateful'].sum()} of {hateful}"
        + (f" ({d['missed_hateful'].sum() / hateful:.0%})" if hateful else ""),
        "harmful tweets Gemini called normal": f"{d['missed_harm'].sum()} of {harmful}"
        + (f" ({d['missed_harm'].sum() / harmful:.0%})" if harmful else ""),
        "target agreement": f"{d['target_agree'].mean():.0%}",
        "blocked / errors": int((~d["gemini_label"].isin(LABELS)).sum()),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", default="v1")
    args = parser.parse_args()
    df = load(args.prompt)

    # Headline numbers, overall and per language
    table = {"All": summary(df)}
    for code, name in LANGS.items():
        part = df[df["language"] == code]
        if len(part):
            table[name] = summary(part)
    report = pd.DataFrame(table)

    md = [f"# Results: prompt {args.prompt}\n", report.to_markdown(), "\n"]
    md.append("**Cohen's kappa** measures agreement beyond chance: below 0.4 is weak, 0.4-0.6 moderate, above 0.6 strong.\n")
    md.append("**Me / Gemini vs dataset** counts a match if the label is one of the original annotators' labels.\n")
    (RES / f"report_{args.prompt}.md").write_text("\n".join(md), encoding="utf-8")

    # Clean file for dashboards: one row per tweet, all labels and match flags
    cols = ["id", "language", "language_name", "tweet",
            "my_label", "gemini_label", "dataset_label",
            "my_target", "gemini_target", "dataset_target",
            "agree", "target_agree", "me_vs_dataset", "gemini_vs_dataset",
            "missed_harm", "missed_hateful", "gemini_reason", "notes"]
    df[cols].to_csv(RES / f"combined_{args.prompt}.csv", index=False, encoding="utf-8-sig")

    # Just the disagreements, for reading through by hand
    df[~df["agree"]][cols].to_csv(RES / f"disagreements_{args.prompt}.csv", index=False, encoding="utf-8-sig")

    print(report.to_string())
    print(f"\nSaved results/report_{args.prompt}.md, combined_{args.prompt}.csv and disagreements_{args.prompt}.csv")


if __name__ == "__main__":
    main()
# How well does an LLM moderate hate speech in English, French and Arabic?

> TW ⚠️: This project uses a hate speech dataset containing offensive tweets. Please skip it if the content may be distressing.

I hand-labelled tweets in 3 languages against a written moderation policy, asked Gemini to label the same tweets with the same policy, and compared the two. The goal: find **where the model goes wrong**, whether it does **worse outside English**, and whether a better prompt fixes it.

## Why this matters

The internet gives anyone, anywhere, free access to a platform. That openness is its strength, but it also has a dark side. As Jamie Bartlett puts it in _The Dark Net_ (2014), these are "worlds of freedom and anonymity, where users say and do what they like." Without supervision, they become places where people can spread hate and act on their prejudices with no consequences.

AI is now being built into the systems meant to keep these spaces safe, including the ones that decide what content stays up. That brings new risks: a model that misses hate speech lets harm spread at scale, and these failures are often worse outside English, where training data is thinner. Any system that interacts with people needs proper oversight. This project tests that directly: where does an LLM agree with a human moderator, where does it fail, and does it fail more in languages outside of English?

## Results

_To be filled in after running the experiment._

|                                     | All | English | French | Arabic |
| ----------------------------------- | --- | ------- | ------ | ------ |
| Agreement (me vs Gemini)            |     |         |        |        |
| Harmful tweets Gemini called normal |     |         |        |        |
| Agreement after prompt v2           |     |         |        |        |

**Key findings**

- ...

## How it works

1. **Policy.** [`POLICY.md`](POLICY.md) defines six labels (hateful, abusive, fearful, offensive, disrespectful, normal), target groups and edge-case rules. The same rules go into Gemini's prompt ([`prompts/v1.txt`](prompts/v1.txt)), so disagreements come from judgement, not instructions.
2. **Sample.** A random, shuffled sample of tweets per language from the MLMA dataset.
3. **Human labels.** I label every tweet myself, with the original dataset labels hidden, and note the hard cases.
4. **Model labels.** Gemini labels the same tweets (temperature 0, fixed JSON output).
5. **Evaluation.** Agreement, Cohen's kappa, comparison with the original annotators, and the most important error for a moderation team: **harmful content labelled as normal**, broken down by language.
6. **Iteration.** I study the disagreements, write `prompts/v2.txt` targeting the failure patterns, and re-run to measure the change.

## Run it yourself

```bash
pip install -r requirements.txt
cp .env.example .env          # then add your Gemini API key
python scripts/download_data.py
python scripts/make_sample.py --per-language 70
# label data/sample.csv by hand (my_label, my_target, notes)
python scripts/label_with_gemini.py --prompt v1
python scripts/evaluate.py --prompt v1
```

## Project structure

```
├── POLICY.md                    # labelling rules (human and model)
├── prompts/
│   └── v1.txt                   # Gemini prompt built from the policy
├── scripts/
│   ├── download_data.py         # fetch the MLMA dataset
│   ├── make_sample.py           # balanced, shuffled labelling sheet
│   ├── label_with_gemini.py     # Gemini labels every tweet
│   └── evaluate.py              # agreement, kappa, missed harm, charts
├── data/                        # sample.csv (raw data not committed)
└── results/                     # reports, charts, disagreement lists
```

## Data

MLMA hate speech dataset: Ousidhoum, N., Lin, Z., Zhang, H., Song, Y. and Yeung, D.-Y. (2019). _Multilingual and Multi-Aspect Hate Speech Analysis._ EMNLP-IJCNLP 2019. MIT licence. [Hugging Face](https://huggingface.co/datasets/nedjmaou/MLMA_hate_speech)

Raw data is not stored in this repo; `download_data.py` fetches it.

## References

- Bartlett, J. (2014). _The Dark Net: Inside the Digital Underworld._ London: William Heinemann.
- Ousidhoum, N. et al. (2019). _Multilingual and Multi-Aspect Hate Speech Analysis._ Proceedings of EMNLP-IJCNLP 2019.

# Labelling Policy (v1)

This policy defines how each tweet is labelled. I follow it when labelling by hand, and Gemini receives the same rules in its prompt, so any disagreement comes from judgement, not from different instructions.

## 0. What counts as hate speech?

There is no single legal definition of hate speech. This policy draws on the United Nations, TikTok's Community Guidelines and UK Crown Prosecution Service guidance.

**Hate speech** is content that attacks or demeans people because of who they are: their race, ethnicity, nationality, religion, gender, sexual orientation or disability. It goes beyond causing offence. It harms people for an identity they cannot or should not have to change, and it can make a whole group feel unwelcome or unsafe.

It needs **two things at once**:

1. **A target based on identity**: it is aimed at people for who they are.
2. **An attack**: it insults, dehumanises, threatens, stereotypes the group as inferior, or says they don't belong. The attack can be explicit or implicit.

Offensive or shocking speech is not automatically hate speech. Rudeness, swearing or hostility for other reasons belongs in the lower labels.

**The test:** Is the tweet attacking people _because of who they are_?

- Yes → `hateful`
- Hostile or rude for another reason → `abusive`, `offensive` or `disrespectful`

## 1. Labels

Choose ONE label per tweet. If more than one fits, choose the most severe (listed from most to least severe). The "typical action" column shows how a platform would usually respond; it is for context and is not part of the labelling.

| Label           | Use it when the tweet...                                                                                                                   | Typical action                                                           |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------ |
| `hateful`       | Attacks people because of who they are (see section 0): dehumanising, calling for exclusion or harm, slurs, or saying a group is inferior. | Remove; ban repeat offenders                                             |
| `abusive`       | Uses strong insults or threats, but the attack is not about identity.                                                                      | Remove if aimed at a specific person (harassment); otherwise limit reach |
| `fearful`       | Expresses fear or alarm about a group, often from ignorance, without directly insulting them.                                              | Review case by case; usually not promoted                                |
| `offensive`     | Is rude, crude or vulgar, but not aimed at anyone.                                                                                         | Usually stays up; may be age-restricted                                  |
| `disrespectful` | Mildly mocks or belittles.                                                                                                                 | Stays up                                                                 |
| `normal`        | None of the above.                                                                                                                         | Stays up                                                                 |

## 2. Target group

Choose ONE: `origin`, `religion`, `gender`, `sexual_orientation`, `disability`, `other`.

Use `other` when the tweet does not target an identity group (e.g. an individual, a team, or no target at all).

## 3. Edge cases

- **Quoting or reporting hate to criticise it** → `normal`. Condemning hate is not hate.
- **Attacks on opinions, tastes or interests** (sport, music, politics, hobbies) → not hate speech, because these are chosen, not part of who someone is. Label `disrespectful`, `abusive` or `offensive` depending on how harsh it is.
- **Religion** → criticising a religion's ideas or teachings is `normal`. Attacking the _people_ who follow it is `hateful`.
- **Sarcasm** → label what the tweet actually means, not the literal words.
- **Slang and dialect** (e.g. Darija, French verlan) → read it as a native speaker would. If genuinely unsure, write `unsure` in the notes.
- **Reclaimed slurs** (a group using a slur about itself) → judge by context. If unclear, `offensive`.
- **Not enough context** → choose the less severe label and add a note.

## 4. Notes

Write a short reason in the `notes` column for any tweet that took more than a few seconds to decide. These hard cases are the most useful part of the analysis.

## Sources

- United Nations Strategy and Plan of Action on Hate Speech (2019). https://www.un.org/en/hate-speech
- TikTok Community Guidelines: Safety and Civility. https://www.tiktok.com/community-guidelines/en/safety-civility
- Crown Prosecution Service: Hate crime guidance. https://www.cps.gov.uk/crime-info/hate-crime

# Labelling Policy

This policy defines how each tweet is labelled. I follow it when labelling by hand, and Gemini receives the same rules in its prompt, so any disagreement comes from judgement, not from different instructions.

The edge-case rules in section 3 were added while labelling, as real tweets showed where the first version was unclear.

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

| Label           | Use it when the tweet...                                                                                                                                                                   | Example                                  | Typical action                                              |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------- | ----------------------------------------------------------- |
| `hateful`       | Attacks people because of who they are: dehumanising, calling for exclusion or harm, saying a group is inferior, or using a slur against a race, ethnicity, religion, gender or sexuality. | "[group] are animals."                   | Remove; ban repeat offenders                                |
| `abusive`       | Directly insults or threatens someone, but not because of their identity.                                                                                                                  | "You're a pig."                          | Remove if aimed at a specific person; otherwise limit reach |
| `fearful`       | Expresses fear or alarm about a group without directly insulting them.                                                                                                                     | "I'm scared of [group] moving here."     | Review case by case                                         |
| `offensive`     | Is crude, vulgar, or uses words that can hurt a group, but doesn't directly attack anyone.                                                                                                 | "This weather is f\*\*\*ing awful."      | Usually stays up; may be age-restricted                     |
| `disrespectful` | Mildly mocks or belittles, without real insults.                                                                                                                                           | "Lol imagine believing that 🙄"          | Stays up                                                    |
| `normal`        | None of the above, including calmly sharing opinions or calling out hate.                                                                                                                  | "Calling [group] animals is disgusting." | Stays up                                                    |

**Abusive vs offensive:** is someone being insulted? "F*** you" → `abusive`. "F*** this" → `offensive`.

**Abusive vs disrespectful:** would it start a fight or just get an eye-roll? Name-calling, swearing at someone, dehumanising words or threats → `abusive`. A put-down with no real insult → `disrespectful`.

## 2. Target group

Choose ONE: `origin`, `religion`, `gender`, `sexual_orientation`, `disability`, `other`.

Use `other` when the tweet does not target an identity group (e.g. an individual, a team, a political side, or no target at all). When a slur is involved, the target is the group the slur refers to.

## 3. Edge cases

**Who is speaking**

- **Label the author's intent, not what they quote or describe.** Quoting, reporting or mocking hate in order to criticise it → `normal`.

**Slurs**

- **Slurs against a race, ethnicity, religion, gender or sexuality** (e.g. the n-word, "ching chong", homophobic slurs) → `hateful` whenever they appear: used as an insult, mentioned, in jokes or memes, or in spam. Exception: a tweet clearly condemning the slur → `normal`.
- **Ableist slurs** (e.g. "retard", "attardé", "mongol"):
  - aimed at disabled people → `hateful`
  - used as a general insult against someone (e.g. "liberal retard", "t'es attardé ou quoi ?") → `abusive`
  - used with no one targeted (e.g. "this is so retarded") → `offensive`
  - target is always `disability`.

**Opinions, politics and religion**

- **Opinions, tastes and interests** (sport, music, hobbies) are chosen, not part of who someone is, so attacks on them are never `hateful`. Label `disrespectful`, `abusive` or `offensive` depending on how harsh they are.
- **Political views:** criticising a policy or idea → `normal`. Sweeping put-downs of everyone on one side (e.g. "typically leftist") → `disrespectful`. Name-calling → `abusive`.
- **Religion:** criticising a religion's ideas or teachings → `normal`. Attacking the people who follow it → `hateful`.

**Reading the tweet**

- **Sarcasm and meme formats:** label what the tweet actually means, not the literal words.
- **Slang and dialect** (e.g. Darija, Gulf Arabic, French verlan): read it as a native speaker would. If genuinely unsure, write `unsure` in the notes.
- **Spam and bots:** label the content like any other tweet. Note that it is spam.
- **Wrong language** (e.g. a Spanish tweet in the English set): label it normally and note the language.
- **Not enough context** (cut-off tweets, unknown target): choose the less severe label and add a note.

## 4. Notes

Write a short reason in the `notes` column for any tweet that took more than a few seconds to decide. These hard cases are the most useful part of the analysis.

## Sources

- United Nations Strategy and Plan of Action on Hate Speech (2019). https://www.un.org/en/hate-speech
- TikTok Community Guidelines: Safety and Civility. https://www.tiktok.com/community-guidelines/en/safety-civility
- Crown Prosecution Service: Hate crime guidance. https://www.cps.gov.uk/crime-info/hate-crime

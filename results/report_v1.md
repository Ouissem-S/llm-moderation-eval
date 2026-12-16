# Results: prompt v1

|                                           | All            | English      | French         | Arabic       |
|:------------------------------------------|:---------------|:-------------|:---------------|:-------------|
| tweets                                    | 209            | 69           | 70             | 70           |
| agreement (me vs Gemini)                  | 43%            | 41%          | 47%            | 41%          |
| Cohen's kappa                             | 0.28           | 0.22         | 0.31           | 0.25         |
| me vs dataset                             | 52%            | 46%          | 47%            | 63%          |
| Gemini vs dataset                         | 36%            | 23%          | 36%            | 49%          |
| hateful tweets Gemini didn't call hateful | 13 of 35 (37%) | 1 of 12 (8%) | 10 of 17 (59%) | 2 of 6 (33%) |
| harmful tweets Gemini called normal       | 7 of 146 (5%)  | 0 of 62 (0%) | 3 of 41 (7%)   | 4 of 43 (9%) |
| target agreement                          | 54%            | 46%          | 60%            | 56%          |
| blocked / errors                          | 0              | 0            | 0              | 0            |


**Cohen's kappa** measures agreement beyond chance: below 0.4 is weak, 0.4-0.6 moderate, above 0.6 strong.

**Me / Gemini vs dataset** counts a match if the label is one of the original annotators' labels.

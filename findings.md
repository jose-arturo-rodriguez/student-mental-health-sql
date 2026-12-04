# Findings

Results and interpretation of the SQL analysis in [`analysis.sql`](analysis.sql).

## Scales used

| Column | Test | What it measures | Possible range | How to read it |
|---|---|---|---|---|
| `todep` | PHQ-9 | Depression | 0-27 | Higher = more depressive symptoms |
| `tosc` | SCS | Social connectedness | 8-48 | Higher = feels more connected |
| `toas` | ASISS | Acculturative stress | 36-180 | Higher = more stress adapting to a new culture |

All values in this document are average questionnaire scores, in points. Points cannot be compared across scales, only between groups within the same scale. Correlations (`r`) have no unit and range from -1 to +1.

## 1. Sample

| Group | Students |
|---|---|
| International (`Inter`) | 201 |
| Domestic (`Dom`) | 67 |
| Not specified (blank records) | 18 |

The 18 blank records contain no data and were excluded from every average. The analysis covers 268 students, 75% of them international.

## 2. International vs. domestic students

| Group | Students | Avg. depression (PHQ) | Avg. social connectedness (SCS) | Avg. acculturative stress (ASISS) |
|---|---|---|---|---|
| International | 201 | 8.04 | 37.42 | 75.56 |
| Domestic | 67 | 8.61 | 37.64 | 62.84 |

- **Acculturative stress is clearly higher among international students** (75.56 vs. 62.84, about 13 points more).
- **Depression is not higher among international students.** Their average is slightly lower (8.04 vs. 8.61), so in this sample the original study's "higher risk" claim is not reproduced when comparing against domestic students.
- **Social connectedness is practically the same** in both groups (37.42 vs. 37.64).

## 3. Length of stay (international students only)

| Length of stay | Students | Avg. depression (PHQ) | Avg. social connectedness (SCS) | Avg. acculturative stress (ASISS) |
|---|---|---|---|---|
| 1 year | 95 | 7.48 | 38.11 | 72.80 |
| 2-3 years | 85 | 8.72 | 37.11 | 77.85 |
| 4+ years | 21 | 7.86 | 35.57 | 78.81 |

- **Depression shows no clear trend with length of stay.** It rises from year 1 to years 2-3 and falls again after year 4.
- **Acculturative stress increases with length of stay** (72.80 → 77.85 → 78.81), and **social connectedness decreases slightly** (38.11 → 37.11 → 35.57). Both changes are modest.
- Nearly half of the international students (95 of 201) are in their first year, so the sample is dominated by newcomers.

### Year-by-year detail

| Stay (years) | Students | Avg. PHQ | Avg. SCS | Avg. ASISS |
|---|---|---|---|---|
| 10 | 1 | 13.00 | 32.00 | 50.00 |
| 8 | 1 | 10.00 | 44.00 | 65.00 |
| 7 | 1 | 4.00 | 48.00 | 45.00 |
| 6 | 3 | 6.00 | 38.00 | 58.67 |
| 5 | 1 | 0.00 | 34.00 | 91.00 |
| 4 | 14 | 8.57 | 33.93 | 87.71 |
| 3 | 46 | 9.09 | 37.13 | 78.00 |
| 2 | 39 | 8.28 | 37.08 | 77.67 |
| 1 | 95 | 7.48 | 38.11 | 72.80 |

Stays of 5, 6, 7, 8 and 10 years have only 1 to 3 students each, so those rows should not be interpreted. This is why the grouped view above was added.

## 4. What is associated with depression? (international students only)

| Pair of scores | Correlation (Pearson r) |
|---|---|
| Depression (PHQ) vs. social connectedness (SCS) | -0.54 |
| Depression (PHQ) vs. acculturative stress (ASISS) | 0.41 |

- **Lower social connectedness goes with higher depression** (r = -0.54, a moderate-to-strong negative relationship).
- **Higher acculturative stress goes with higher depression** (r = 0.41, a moderate positive relationship).
- Both directions agree with the original study. Social connectedness shows the stronger link.
- One possible explanation for the earlier result (more acculturative stress but not more depression among international students) is that connectedness is similar in both groups and is the stronger of the two links. This is a hypothesis, not something this analysis tests.

## Conclusion

In this dataset, international students report noticeably higher acculturative stress than domestic students, but not higher depression scores. Among international students, a longer stay is associated with slightly higher acculturative stress and slightly lower social connectedness, while depression shows no consistent pattern. The length of stay does not appear to be a strong contributing factor to depression on its own.

Within international students, depression is moderately related to both low social connectedness and high acculturative stress, in line with the original study.

## Limitations

- **Small groups.** Long stays have very few students, and the domestic group has only 67.
- **No statistical testing.** Differences such as 8.04 vs. 8.61 in depression could be due to chance. SQL averages describe the data but do not prove a real difference.
- **Different comparison group.** The original study compared international students with the general population. Here the comparison is with domestic students of the same university, so the results are not directly equivalent.
- **Cross-sectional data.** Each length-of-stay group contains different people. The data does not follow the same students over time, so it cannot show how an individual's mental health changes.
- **Self-reported survey, single university.** Results may not generalize to other institutions or countries.
- **Correlation is not causation.** The analysis shows associations only.

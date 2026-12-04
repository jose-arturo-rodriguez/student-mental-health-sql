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

## 2. Did the data need preprocessing?

Before averaging, it is worth asking whether the data needs to be cleaned or transformed. Two common steps are removing extreme values (outliers) and normalizing columns. Here is what each one means and whether it applies to this dataset.

### What was already done

- **Blank records removed.** 18 rows had no data in any field. They were excluded from every average (see section 1).
- **Small groups combined, not deleted.** Stays of 5 to 10 years have only 1 to 3 students each. Instead of dropping them, they were grouped into "4+ years" so they still count but no longer produce unstable averages on their own (see section 4 and Chart 3).

### Removing high or low values (outliers)

An outlier is a value far away from the rest. There are two very different kinds:

1. **Impossible values.** A score outside the test's range, such as a PHQ-9 of 35 when the maximum is 27, or a negative score. These are data-entry errors and should be fixed or removed.
2. **Valid but extreme values.** A PHQ-9 of 25 is unusual, but it is a real student reporting severe symptoms.

For this project, **valid extreme scores should not be removed.** The three scores come from validated questionnaires with fixed minimum and maximum values, so a value cannot run away to something absurd the way income or reaction times can. And the students with very high depression or stress scores are exactly the people the question is about. Removing them would make both groups look healthier than they are and could hide real differences.

What should be checked is that every score falls inside its valid range (PHQ-9 0-27, SCS 8-48, ASISS 36-180). The results of that check on the raw data are below.

### Results of the check on the raw data

The full `students` table was exported from DataCamp and run through `charts.py --csv` (286 rows, 268 students after removing the 18 blank records).

| Score | Lowest | Highest | Median | Outside valid range | Flagged by 1.5 x IQR rule |
|---|---|---|---|---|---|
| Depression (PHQ-9, 0-27) | 0 | 25 | 8 | 0 | 7 |
| Social connectedness (SCS, 8-48) | 8 | 48 | 40 | 0 | 1 |
| Acculturative stress (ASISS, 36-180) | 36 | 145 | 72 | 0 | 1 |

- **There are no impossible values.** Every score is inside its test's range, and none of the 268 students is missing a score or a length of stay. The 18 blank records are blank in every column.
- **The flagged values are real, not errors.** The 7 flagged depression scores (20 to 25 points) all belong to students in the "severe" depression category, where the PHQ-9 cutoff is 20. The flagged connectedness score is one domestic student at 8 points, the lowest possible. The flagged stress score is one international student at 145 points. All of these are possible answers on the questionnaires.
- **Removing them would barely change the results.** As a test, the 8 flagged students were taken out. Average depression then drops to 7.67 for international and 8.20 for domestic students (from 8.04 and 8.61), so domestic students still score about half a point higher. The stress gap stays at about 12 points (74.83 vs. 62.92), and the correlations hardly move (r = -0.52 and 0.43, from -0.54 and 0.41). The conclusions do not depend on these students, so **all of them were kept.**
- **Medians tell the same story as averages.** International vs. domestic medians are 8 vs. 9 points for depression, 40 vs. 39 for connectedness and 75 vs. 64 for stress.
- **Many students hit the top of the connectedness scale.** 29 international students (14%) and 16 domestic students (24%) scored the maximum of 48. This is called a ceiling effect: the test cannot tell apart students who are very connected from those who are extremely connected. It is not an error, but it means the SCS averages slightly understate differences among the most connected students.

One place where extreme values do matter is **correlation**. A few unusual students can pull a Pearson correlation up or down. The usual way to check this is not to delete them but to also compute a Spearman correlation, which works on ranks instead of raw scores and is less sensitive to extreme values. If both give similar numbers, the result does not depend on a few students. On the raw data they agree closely: depression vs. connectedness is -0.54 (Pearson) and -0.50 (Spearman), and depression vs. stress is 0.41 (Pearson) and 0.44 (Spearman).

### Normalizing columns

**Normalization** means rescaling a column so it sits on a common scale. The two most common versions are:

- **Min-max normalization:** convert each score to a 0-1 range. A PHQ-9 of 13.5 becomes 0.5, because it is halfway between 0 and 27.
- **Standardization (z-scores):** express each score as how many standard deviations it is above or below the average. A z-score of +1 means "one standard deviation above the average student", 0 means "exactly average".

Normalization is useful when you need to **combine or compare columns measured on different scales** (for example, adding depression and stress into one index, or asking "is this student more unusual in depression or in stress?"), and for some machine-learning methods that are sensitive to scale, such as k-means clustering.

**It is not needed for this analysis**, for three reasons:

1. **Every comparison is within one scale.** International vs. domestic depression is PHQ-9 vs. PHQ-9, so both numbers are already on the same scale.
2. **Correlation is not affected by rescaling.** Pearson's r gives exactly the same value whether the scores are raw, min-max normalized or standardized.
3. **Raw points are easier to read.** "8.04 vs. 8.61 points on a 0-27 scale" means something to a reader who knows the PHQ-9. A z-score of -0.08 does not.

The charts below borrow one idea from min-max normalization: each axis covers the **full possible range of its test** (for example 0-27 for PHQ-9). This puts the three scales on a comparable visual footing and avoids making a small difference look large by zooming in.

### Summary

| Step | Needed? | Why |
|---|---|---|
| Remove blank records | Yes, done | They contain no data |
| Check scores are within the valid range | Yes, done | No values outside the valid ranges were found |
| Remove valid high or low scores | No | The 8 flagged students are real answers, and removing them does not change the conclusions |
| Combine very small groups | Yes, done | Averages of 1-3 students are not reliable |
| Normalize or standardize | No | All comparisons are within one scale, and correlation is unaffected |
| Spearman correlation as a robustness check | Yes, done | Spearman and Pearson agree, so a few extreme students do not drive the correlations |

## 3. International vs. domestic students

| Group | Students | Avg. depression (PHQ) | Avg. social connectedness (SCS) | Avg. acculturative stress (ASISS) |
|---|---|---|---|---|
| International | 201 | 8.04 | 37.42 | 75.56 |
| Domestic | 67 | 8.61 | 37.64 | 62.84 |

- **Acculturative stress is clearly higher among international students** (75.56 vs. 62.84, about 13 points more).
- **Depression is not higher among international students.** Their average is slightly lower (8.04 vs. 8.61), so in this sample the original study's "higher risk" claim is not reproduced when comparing against domestic students.
- **Social connectedness is practically the same** in both groups (37.42 vs. 37.64).

![International vs. domestic students](charts/1_international_vs_domestic.png)

**Chart 1** shows the three average scores side by side, one panel per test. Blue is international students, orange is domestic. Each panel's axis covers the full range of its test, so the length of a bar reflects where the average sits on the real scale. The depression and connectedness bars are almost the same length in both groups, while the stress bar is visibly longer for international students. The panels should be read one at a time, because points are not comparable across tests.

## 4. Length of stay (international students only)

| Length of stay | Students | Avg. depression (PHQ) | Avg. social connectedness (SCS) | Avg. acculturative stress (ASISS) |
|---|---|---|---|---|
| 1 year | 95 | 7.48 | 38.11 | 72.80 |
| 2-3 years | 85 | 8.72 | 37.11 | 77.85 |
| 4+ years | 21 | 7.86 | 35.57 | 78.81 |

- **Depression shows no clear trend with length of stay.** It rises from year 1 to years 2-3 and falls again after year 4.
- **Acculturative stress increases with length of stay** (72.80 → 77.85 → 78.81), and **social connectedness decreases slightly** (38.11 → 37.11 → 35.57). Both changes are modest.
- Nearly half of the international students (95 of 201) are in their first year, so the sample is dominated by newcomers.

![International students by length of stay](charts/2_length_of_stay.png)

**Chart 2** follows each average across the three length-of-stay groups, with the number of students under each label. On the full test ranges all three lines are fairly flat. Depression goes up and back down, connectedness drifts down by about 2.5 points, and stress drifts up by about 6 points. The "4+ years" point is based on only 21 students, so it is less certain than the other two.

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

![Students per year of stay](charts/3_students_per_year_of_stay.png)

**Chart 3** shows how many students are behind each year-by-year average. Most international students have been in Japan for 1 to 3 years, and from year 5 onwards there are only 1 to 3 students per year (gray bars). An average of one student is just that student's score, which is why, for example, the 0.00 depression score at 5 years or the 13.00 at 10 years should not be read as trends.

## 5. What is associated with depression? (international students only)

| Pair of scores | Correlation (Pearson r) |
|---|---|
| Depression (PHQ) vs. social connectedness (SCS) | -0.54 |
| Depression (PHQ) vs. acculturative stress (ASISS) | 0.41 |

- **Lower social connectedness goes with higher depression** (r = -0.54, a moderate-to-strong negative relationship).
- **Higher acculturative stress goes with higher depression** (r = 0.41, a moderate positive relationship).
- Both directions agree with the original study. Social connectedness shows the stronger link.

![Correlations with depression](charts/4_correlations.png)

**Chart 4** shows the two correlations on their full -1 to +1 scale. A bar to the left means the two scores move in opposite directions (more connectedness, less depression). A bar to the right means they move together (more stress, more depression). Neither bar comes close to -1 or +1, so these are clear but moderate relationships: many students do not follow the pattern.
- One possible explanation for the earlier result (more acculturative stress but not more depression among international students) is that connectedness is similar in both groups and is the stronger of the two links. This is a hypothesis, not something this analysis tests.

## Charts

All charts are generated by [`charts.py`](charts.py) with matplotlib and saved in the [`charts/`](charts/) folder.

- `python charts.py` draws Charts 1-4 from the SQL results shown in this document. No raw data is needed.
- `python charts.py --csv students.csv` also loads a CSV export of the `students` table and:
  - prints a data-quality report: blank rows, minimum and maximum of each score, values outside the valid range, values flagged by the 1.5 x IQR rule, and Pearson vs. Spearman correlations;
  - draws score distributions (histograms), box plots by group, and scatter plots of depression against connectedness and stress for international students.

The raw dataset is not included in this repository. Charts 5-7 below were made from a CSV export of the `students` table in DataCamp.

![Score distributions](charts/5_distributions.png)

**Chart 5** shows how scores are spread out in each group, as the share of students at each score, so the larger international group and the smaller domestic group can be compared directly. Depression is bunched at low-to-middle scores with a thin tail of high scores. Connectedness is the opposite: most students score high, with a spike at the maximum of 48 (the ceiling effect described in section 2). For stress, the international curve sits clearly to the right of the domestic one, which is the 13-point gap from section 3 seen student by student.

![Box plots](charts/6_boxplots.png)

**Chart 6** summarizes the same data as box plots. The thick line is the median, the box holds the middle half of the students, and the whiskers reach the furthest values that are not flagged. The circles are the values the 1.5 x IQR rule flags, calculated separately for each group. For depression these are the students with severe symptoms, which is why they were kept (see section 2). The depression and connectedness boxes overlap almost completely, while the international stress box is shifted to the right.

![Scatter plots](charts/7_scatter.png)

**Chart 7** shows one dot per international student. On the left, students with lower connectedness tend to have higher depression scores, and 4 of the 5 international students with depression scores of 20 or more have fewer than 25 connectedness points. On the right, higher stress goes with higher depression, but the cloud is looser. Both clouds are wide, which matches the moderate correlations: the relationship is real but many students do not follow it.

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
- **Ceiling effect on social connectedness.** 17% of students scored the maximum SCS score, so the test cannot separate the most connected students from each other (see section 2).

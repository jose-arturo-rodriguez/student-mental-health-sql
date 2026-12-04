# Does Studying Abroad Affect Mental Health?

A SQL analysis of mental health scores among international and domestic students at a Japanese university.

## Context

In 2018, a Japanese international university surveyed its students and published a study the following year. It found that international students have a higher risk of mental health difficulties than the general population, and that social connectedness and acculturative stress are predictive of depression.

This project uses the survey data to check whether a similar pattern appears when comparing international and domestic students, and whether the **length of stay** plays a role.

## Questions

1. How do depression, social connectedness and acculturative stress compare between international and domestic students?
2. Do these scores change with the length of stay of international students?
3. Are social connectedness and acculturative stress related to depression among international students?

## Data

* **Table:** `students`, with 268 survey respondents (201 international, 67 domestic) plus 18 blank records that were excluded from the averages.
* **Key columns:**

|Column|Description|Test|Possible range|
|-|-|-|-|
|`inter_dom`|International or domestic student|n/a|n/a|
|`stay`|Length of stay, in years|n/a|n/a|
|`todep`|Depression score|PHQ-9|0-27 (higher = more depressive symptoms)|
|`tosc`|Social connectedness score|SCS|8-48 (higher = more connected)|
|`toas`|Acculturative stress score|ASISS|36-180 (higher = more stress)|

All results below are **average questionnaire scores, in points**, not physical units. Points cannot be compared across scales, only between groups within the same scale. Correlations (`r`) have no unit and range from -1 to +1.

The dataset is not included in this repository. It was accessed through DataCamp.

## Tools

* PostgreSQL
* DataCamp workspace
* Python with matplotlib (charts)

## Key findings

* **Acculturative stress is higher among international students:** 75.56 vs. 62.84 points for domestic students (ASISS test, scale 36-180).
* **Depression is not higher among international students** in this sample: 8.04 vs. 8.61 points (PHQ-9 test, scale 0-27). **Social connectedness is almost the same in both groups:** 37.42 vs. 37.64 points (SCS test, scale 8-48).
* **Length of stay shows no clear pattern with depression** (PHQ-9: 7.48 → 8.72 → 7.86 points for 1 year, 2-3 years and 4+ years). Over the same groups, acculturative stress rises slightly (ASISS: 72.80 → 78.81 points) and social connectedness falls slightly (SCS: 38.11 → 35.57 points).
* **Within international students, depression is associated with low social connectedness** (PHQ-9 vs. SCS, r = -0.54) **and high acculturative stress** (PHQ-9 vs. ASISS, r = 0.41), consistent with the original study.
* **The data needed no further cleaning** beyond removing the 18 blank records. No score is outside its valid range, and the 8 students with extreme scores are real answers. Removing them would not change any conclusion, so they were kept.

![International vs. domestic students](charts/1_international_vs_domestic.png)

See [`findings.md`](findings.md) for full tables, charts, preprocessing notes, interpretation and limitations.

## Reproducing the charts

```bash
pip install matplotlib pandas
python charts.py                     # charts from the SQL results
python charts.py --csv students.csv  # optional: adds data checks and distribution charts
```

## Repository structure

|File|Content|
|-|-|
|[`README.md`](README.md)|Project overview and key findings|
|[`analysis.sql`](analysis.sql)|The five SQL queries used, each with the question it answers|
|[`findings.md`](findings.md)|Results tables, charts, preprocessing notes, interpretation and limitations|
|[`charts.py`](charts.py)|Python script that generates the charts with matplotlib|
|[`charts/`](charts/)|The generated charts (PNG)|

## Skills demonstrated

* Data exploration and cleaning (identifying blank records)
* Aggregation with `GROUP BY`, `COUNT`, `AVG`, `ROUND`
* Conditional logic with `CASE WHEN`
* Correlation analysis with `CORR`
* Data-quality checks in Python: valid ranges, IQR outlier flags, Pearson vs. Spearman robustness
* Deciding whether preprocessing (outlier removal, normalization) is appropriate
* Data visualization with matplotlib
* Interpreting results and stating limitations

## Limitations

Small groups for long stays, no statistical significance tests, a single university, and cross-sectional self-reported data. Correlations do not imply causation. Details are in [`findings.md`](findings.md).

## Author

Jose Arturo Rodriguez · [LinkedIn](https://www.linkedin.com/in/josearturordzruelas/)


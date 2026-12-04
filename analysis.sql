/*
==============================================================================
 Project : Does studying abroad affect mental health?
           International vs. domestic students at a Japanese university
 Tool    : PostgreSQL (DataCamp workspace)
 Table   : students (268 respondents + 18 blank records)
 Source  : Survey of students at a Japanese international university (2018),
           published in 2019. Dataset accessed through DataCamp.
==============================================================================

 Key columns
   inter_dom  Type of student: 'Inter' (international) or 'Dom' (domestic)
   stay       Current length of stay in Japan, in years
   todep      Total depression score        (PHQ-9 test)
   tosc       Total social connectedness    (SCS test)
   toas       Total acculturative stress    (ASISS test)

 Data quality note
   18 records have blank values ('') in every field, including inter_dom.
   They are kept visible in Query 1 and Query 2 as 'Not Specified', and are
   excluded automatically in Queries 3 and 4 by filtering on 'Inter'.
==============================================================================
*/


-- -----------------------------------------------------------------------------
-- Query 1: Sample size
-- Question: How many international vs. domestic students are in the dataset,
--           and how many records are incomplete?
-- -----------------------------------------------------------------------------
SELECT
    CASE
        WHEN inter_dom = '' THEN 'Not Specified'
        ELSE inter_dom
    END AS inter_dom,
    COUNT(*) AS total_students
FROM students
GROUP BY inter_dom
ORDER BY total_students DESC;


-- -----------------------------------------------------------------------------
-- Query 2: International vs. domestic students
-- Question: Do international students show worse depression, social
--           connectedness or acculturative stress scores than domestic ones?
-- -----------------------------------------------------------------------------
SELECT
    CASE
        WHEN inter_dom = '' THEN 'Not Specified'
        ELSE inter_dom
    END AS inter_dom,
    COUNT(*) AS total_students,
    ROUND(AVG(todep), 2) AS average_phq,
    ROUND(AVG(tosc), 2) AS average_scs,
    ROUND(AVG(toas), 2) AS average_as
FROM students
GROUP BY inter_dom
ORDER BY total_students DESC;


-- -----------------------------------------------------------------------------
-- Query 3: Length of stay, grouped
-- Question: Does the length of stay change mental health scores among
--           international students?
-- Note: Stays of 5+ years have only 1-3 students each, so individual averages
--       are unreliable. Grouping them gives more stable comparisons.
-- -----------------------------------------------------------------------------
SELECT
    CASE
        WHEN stay = 1 THEN '1 year'
        WHEN stay BETWEEN 2 AND 3 THEN '2-3 years'
        ELSE '4+ years'
    END AS stay_group,
    COUNT(*) AS count_int,
    ROUND(AVG(todep), 2) AS average_phq,
    ROUND(AVG(tosc), 2) AS average_scs,
    ROUND(AVG(toas), 2) AS average_as
FROM students
WHERE inter_dom = 'Inter'
GROUP BY stay_group
ORDER BY MIN(stay);


-- -----------------------------------------------------------------------------
-- Query 4: Length of stay, year by year (original challenge query)
-- Question: What is the average PHQ-9, SCS and ASISS score for each length of
--           stay among international students?
-- Note: Read together with count_int. Stays of 5, 6, 7, 8 and 10 years have
--       between 1 and 3 students each.
-- -----------------------------------------------------------------------------
SELECT stay,
       COUNT(inter_dom) AS count_int,
       ROUND(AVG(todep), 2) AS average_phq,
       ROUND(AVG(tosc), 2) AS average_scs,
       ROUND(AVG(toas), 2) AS average_as
FROM students
WHERE inter_dom = 'Inter'
GROUP BY stay
ORDER BY stay DESC;


-- -----------------------------------------------------------------------------
-- Query 5: Correlation between depression and its suspected drivers
-- Question: Are lower social connectedness and higher acculturative stress
--           associated with higher depression scores among international
--           students (as the original study suggests)?
-- Note: CORR() returns the Pearson correlation coefficient (-1 to +1).
--       The ::numeric cast is needed so ROUND() accepts two arguments.
-- -----------------------------------------------------------------------------
SELECT ROUND(CORR(todep, tosc)::numeric, 2) AS phq_vs_scs,
       ROUND(CORR(todep, toas)::numeric, 2) AS phq_vs_as
FROM students
WHERE inter_dom = 'Inter';

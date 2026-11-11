# Stage 0 — Replication Plan: Freeze the Target

**Paper:** Bertrand, M., & Mullainathan, S. (2004). *Are Emily and Greg More Employable Than Lakisha and Jamal? A Field Experiment on Labor Market Discrimination.* *American Economic Review, 94*(4), 991–1013. [DOI: 10.1257/0002828042002561](https://doi.org/10.1257/0002828042002561)  
**Project:** Resume Discrimination Replication  
**Version:** v1.0 (Stage 0 plan; original paper's Table 1 and Table 4 notes reviewed)  
**Prepared:** 2026-11-11  
**Status:** Stage 0 — replication targets specified before data analysis


## 1. Research Question

Holding other résumé characteristics comparable, do applications assigned **White-sounding names** receive employer callbacks more frequently than applications assigned **African-American-sounding names**?

The treatment of interest is the **perceived racial signal conveyed by an assigned name**. Its effect should not be interpreted as the full effect of an applicant's actual race.

## 2. Research Design

- **Design:** Randomized field experiment involving fictitious résumés submitted to job advertisements.
- **Setting:** Job advertisements in Boston and Chicago, United States.
- **Unit of analysis:** A résumé submitted in response to a particular job advertisement (résumé–job-ad observation).
- **Expected full sample:** 4,870 résumés, according to the project codebook; to be verified against the CSV in Stage 1.
- **Treatment assignment:** Résumés were classified into higher- and lower-quality groups based on credentials and employment histories, with additional qualifications introduced to strengthen the quality distinction. For each job advertisement, typically two résumés from each quality group were selected, and racial-sounding names were randomly assigned within each quality group.
- **Outcome:** Whether the fictitious applicant received a callback or email response for an interview, rather than an actual job offer.
- **Clustering structure:** Multiple résumés were submitted to the same job advertisement, identified by `ad_id`. Statistical inference should account for possible within-ad dependence.

## 3. Replication Targets

### Primary Target — Headline Callback Gap

**Published result to reproduce:** Table 1, p. 997, first row (*All sent résumés*).

| Published benchmark | White-sounding names | African-American-sounding names |
|---|---:|---:|
| Number of résumés | 2,435 | 2,435 |
| Inferred callback count | 235 | 157 |
| Callback rate | 9.65% | 6.45% |

- **Target absolute difference:** Approximately **3.20 percentage points**, calculated as White minus African-American.
- **Target ratio:** Approximately **1.50** (9.65 / 6.45).
- **Reproduction objectives:** Verify group sizes and callback counts; calculate callback rates, absolute and relative differences, the rate ratio, and measures of statistical uncertainty.
- **Original statistical test:** The final column of Table 1 reports a **test of equality of proportions**. The full-sample p-value is displayed as `0.0000` after rounding.

### Secondary Target — Heterogeneity by Résumé Quality

**Published result to reproduce:** Table 4, Panel A, p. 1001 (*Subjective Measure of Quality*), comparing callback rates by assigned name signal and résumé quality.

| Assigned name signal | Résumé quality | N | Callback rate | Inferred callback count |
|---|---|---:|---:|---:|
| White-sounding | Low | 1,212 | 8.50% | 103 |
| White-sounding | High | 1,223 | 10.79% | 132 |
| African-American-sounding | Low | 1,212 | 6.19% | 75 |
| African-American-sounding | High | 1,223 | 6.70% | 82 |

- Compare callback rates for high- versus low-quality résumés within each name group.
- Examine whether the callback-rate difference associated with résumé quality varies by assigned racial signal.
- Treat this as a **prespecified secondary analysis**, undertaken after the primary target is reproduced.
- **Original reported tests:** Panel A reports within-name-group p-values of `0.0557` and `0.6084` for high- versus low-quality comparisons, respectively. **These are not p-values from a between-group interaction test.**

## 4. Variables and Estimand

| Role | Variable | Definition |
|---|---|---|
| Outcome | `call` | 1 if an interview callback or email response was recorded; 0 otherwise |
| Treatment | `white` (derived) | 1 if `race == "w"`; 0 if `race == "b"` |
| Résumé quality | `high_quality` (derived) | Equal to `h`; 1 for high quality, 0 for low quality |
| Clustering identifier | `ad_id` | Identifier for the job advertisement |

The **primary estimand** is

$$
\Delta = E[call_i \mid white_i = 1] - E[call_i \mid white_i = 0].
$$

Under the randomized assignment implemented in the study, this difference identifies the **average causal effect of the racial signal conveyed by the assigned name on callback probability** within the experiment's résumés, advertisements, occupations, locations, and study period.

## 5. Planned Estimation

### A. Descriptive Reproduction of Table 1

1. Count résumés and callbacks in each treatment group.
2. Compute group-specific callback rates, the **percentage-point difference**, the **relative difference**, and the **callback-rate ratio**.
3. Reproduce the two-sample **test of proportions** using the procedure reported in Table 1. Document any differences in test implementation.

### B. Baseline Linear Probability Model (LPM)

$$
call_i = \alpha + \beta\,white_i + \varepsilon_i.
$$

- **Sample:** All observations with valid required variables; no additional restrictions imposed in advance.
- **Controls:** None in the baseline specification.
- **Interpretation:** The OLS estimate of $\beta$ equals the difference between the two sample callback means, in probability units; $100\beta$ is the difference in percentage points.
- **Scope note:** The LPM is a **teaching-oriented baseline specification** for this project. It is **not** an exact reproduction of all Probit specifications in the original paper.

### C. Secondary Analysis: Résumé-Quality Heterogeneity

$$
call_i = \alpha + \beta_1 white_i + \beta_2 high\_quality_i + \beta_3(white_i \times high\_quality_i) + \varepsilon_i.
$$

- The interaction coefficient $\beta_3$ measures the **difference in quality-associated callback gaps across the two assigned name groups**.
- First reproduce the published subgroup callback rates, then examine the interaction regression.
- Do not infer a significant difference between groups merely because an estimate is statistically significant in one group but not in the other.

## 6. Statistical Inference

- **Primary result:** Report the estimated callback-rate difference with a 95% confidence interval and reproduce the two-sample proportion-test p-value displayed in Table 1.
- **LPM inference:** Compare conventional standard errors, heteroskedasticity-robust standard errors (e.g., HC3), and cluster-robust standard errors at the `ad_id` level.
- **Preferred robustness interpretation:** Give particular attention to ad-clustered inference because résumés submitted to the same advertisement may have correlated outcomes.
- Do not select samples or inferential methods after observing statistical significance. Document the rationale for any alternative approach.

## 7. Success Criteria

- [x] Identify the relevant cells and notes in the original paper's Table 1 and Table 4, Panel A.
- [ ] In Stage 1, document the CSV's provenance, dimensions, and full-sample count.
- [ ] Match the published callback rates of **9.65% and 6.45%** when rounded to two decimal places in percentage units.
- [ ] Obtain an absolute callback-rate difference of approximately **3.20 percentage points** at the same reporting precision. If the result differs, check group denominators, missing values, treatment coding, and sample restrictions.
- [ ] Verify that the no-control LPM coefficient equals the directly calculated difference in callback means, within numerical precision.
- [ ] Compare statistical tests and standard errors with the published reporting conventions; do not treat differences caused solely by different valid inferential procedures as automatic replication failures.
- [ ] Document the findings, code version, software versions, data source, and all deviations from this prerecorded plan in the final replication report.

## 8. Scope and Boundaries

**Included in the initial replication:** Full-sample callback rates and their difference from Table 1; the baseline LPM; and résumé-quality heterogeneity from Table 4, Panel A.

**Not included in the initial replication:** Every table or Probit specification in the original paper; exhaustive identification of discrimination mechanisms; structural models; exploratory screening of additional variables; new experiments; or new data collection.

**Interpretation boundary:** Callback differences are not equivalent to differences in eventual hiring. The experiment alone cannot establish every mechanism of discrimination or a universally applicable effect across all labor markets.

## 9. Items to Verify and Version Control

- [x] Review the specified cells, table notes, and reported tests in Table 1 and Table 4, Panel A.
- [ ] **Stage 1:** Verify the teaching CSV's source, redistribution permissions, and any differences from the original research archive. This is a subsequent provenance check, **not a task already completed**.
- [ ] Commit this file in Git with the message `docs: freeze replication targets`. Record the reason for any later revision and preserve the version history.

---

**Related project documents**

- [`01_project_overview.md`](01_project_overview.md): Learning goals and session structure.
- [`02_replication_protocol.md`](02_replication_protocol.md): Stages 0–10 of the replication process.
- [`03_data_codebook.md`](03_data_codebook.md): Key variables and data-validation requirements.
- [`04_reproducible_workflow.md`](04_reproducible_workflow.md): Git, scripting, and reproducibility guidelines.

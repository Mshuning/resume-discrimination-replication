# Project overview

## Central question

Do otherwise similar resumes receive different employer callbacks when the applicant’s name signals a different perceived race?

## Design in one sentence

The researchers responded to help-wanted advertisements in Boston and Chicago using fictitious resumes and randomly assigned names associated with White or African-American applicants.

## Learning objectives

By the end of the module, students should be able to:

1. Translate a broad business question into estimands and testable hypotheses.
2. Explain why random assignment identifies an average treatment effect.
3. Audit a dataset before estimating a model.
4. Reproduce a headline result using means and a linear probability model.
5. Distinguish replication, robustness, and extension.
6. Diagnose threats involving implementation, inference, measurement, and external validity.
7. Build an auditable project using scripts, relative paths, Git commits, and a README.
8. Report sensitive results precisely and ethically.

## Core estimand

Let `call_i` indicate whether resume `i` received a callback, and let `white_i` indicate a White-sounding name. The core estimand is:

`E[call_i | white_i = 1] - E[call_i | white_i = 0]`.

Random assignment makes this difference interpretable as the causal effect of the racial signal conveyed by the assigned name, for the resumes, ads, cities, occupations, and period in the experiment.

## Four-session sequence

### Session 1 — Question, design, and credibility

Read the abstract and design sections; draw the assignment mechanism; define treatment, outcome, unit, estimand, and target population; discuss ethics.

### Session 2 — Data audit and reproduction

Check dimensions, missingness, treatment balance, callback means, difference in means, uncertainty, and the baseline linear probability model.

### Session 3 — Robustness and interpretation

Add pre-treatment controls, explore resume quality and subgroup heterogeneity, discuss multiple testing, clustered dependence, and external validity.

### Session 4 — Research workflow and extension

Rebuild the project from a clean checkout, conduct a code review, write a short replication memo, and propose a preregistered extension.

## Deliverables

- Reproducible code that runs from the project root.
- One main table and one informative figure.
- A 1,500–2,000 word replication memo.
- A one-page preregistration-style extension proposal.
- A short reproducibility statement listing software, data source, transformations, and deviations.


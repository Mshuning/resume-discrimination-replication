# Stage 9 — Replication Deviations and Documentation

## 1. Objective

This stage documents differences between the original research materials, the teaching dataset, and the replication procedures implemented in this project.

The purpose is to distinguish numerical discrepancies from data-format differences and methodological choices, and to assess whether these differences affect the main replication conclusions.

## 2. Data Sources and Variable Differences

The replication used `labor_market_discrimination.csv`, provided by the course instructor.

The dataset was verified to be byte-for-byte identical to the publicly available OpenIntro `lakisha.csv` using SHA-256.

The original OpenICPSR archive contains `lakisha_aer.dta`, with 4,870 observations and 65 variables. The teaching CSV contains the same number of observations but only 63 variables.

Two DTA-only variables, `id` and `ad`, were excluded from the teaching dataset. Other differences primarily involved variable naming conventions, including the mapping of `ofjobs` to `n_jobs`.

After aligning variable names and normalizing missing values, all 63 shared variables matched across all 4,870 observations under the specified comparison criteria.

No discrepancies were detected in the shared analytical data.

## 3. Missing-Value Handling

The CSV was loaded using pandas with `"NA"` recognized as missing.

For the cross-format comparison, blank strings in both the CSV and DTA datasets were normalized to missing values. Data types were not required to match, and numerical comparisons used a tolerance of `rtol=1e-10` and `atol=1e-12`.

Several non-core variables had substantial missingness. However, the variables required by the selected regression models had no missing observations.

All main regression analyses retained the full sample of 4,870 observations.

The raw datasets were not modified.

## 4. Software and Model Specifications

The replication was implemented in Python using pandas, NumPy, SciPy, and statsmodels.

The project used descriptive calculations and Linear Probability Models (LPMs), including baseline, adjusted, and résumé-quality interaction specifications.

These models were selected as part of the teaching-oriented replication plan rather than as an exact reproduction of every regression specification in the original paper.

Inference was examined using conventional OLS, HC3 heteroskedasticity-robust, and advertisement-clustered standard errors.

Advertisement-level clustering was conducted using `ad_id`, with finite-sample covariance and degrees-of-freedom corrections.

Differences from the original paper's complete estimation procedures should therefore be distinguished from numerical failures to reproduce the selected published results.

## 5. Numerical Replication Results

### 5.1 Primary Callback Rates

| Result | Published | Reproduced |
|---|---:|---:|
| White-sounding names | 9.65% | 9.65% |
| African-American-sounding names | 6.45% | 6.45% |
| Absolute callback-rate gap | Approximately 3.20 pp | 3.2033 pp |

The primary descriptive results matched the published values at the reported precision.

The reproduced two-sample proportion test yielded p = 0.000040, consistent with the published value displayed as 0.0000 after rounding.

### 5.2 Résumé-Quality Subgroups

All four subgroup callback rates and sample sizes matched the published values in Table 4, Panel A at the reported precision.

However, minor differences were observed in the within-group proportion tests:

| Comparison | Published p-value | Reproduced p-value |
|---|---:|---:|
| White: High vs. Low | 0.0557 | 0.055189 |
| African-American: High vs. Low | 0.6084 | 0.603708 |

The discrepancies were small and did not materially change the interpretation of the tests.

The precise reasons for these differences have not been established. Differences in statistical testing procedures or inference conventions remain possible explanations requiring further verification.

### 5.3 Additional Interaction Analysis

The replication estimated a quality interaction model using `white × h`.

The interaction coefficient was 0.017781, representing approximately 1.78 percentage points.

The interaction was not statistically significant under conventional OLS inference (p = 0.2534) or advertisement-clustered inference (p = 0.1102).

This interaction test was a prespecified component of the teaching replication plan and should not be treated as a directly published estimate unless independently verified against the original analysis.

## 6. Deviations from the Prespecified Plan

No substantive changes to the primary target, secondary subgroup target, treatment definition, outcome definition, or full-sample analysis strategy were made during the completed analyses.

The primary descriptive replication, adjusted LPMs, quality interaction analysis, and alternative covariance estimators followed the scope established in Stage 0 and the replication protocol.

Implementation-level corrections, such as resolving Python indexing errors, did not alter the substantive specifications or results.

## 7. Remaining Verification Limitations

The exact transmission path from the original research archive to the instructor-provided CSV has not been established, although the teaching CSV matches OpenIntro and its shared variables match the archived DTA.

The exact procedures underlying the small differences in published and reproduced subgroup p-values have not been established.

The replication did not attempt to reproduce every original regression specification or every published table.

## 8. Software Environment

- Python: 3.13.12
- pandas: 3.0.1
- NumPy: 2.4.3
- SciPy: 1.17.1
- statsmodels: 0.14.6
- matplotlib: 3.11.2

## 9. Overall Assessment

The primary and secondary descriptive replication targets were successfully reproduced at the reported precision.

The observed differences primarily involved data format, variable availability, methodological implementation, and small discrepancies in subgroup inference results.

No numerical discrepancies were found that materially changed the main conclusions.

The replication therefore supports the selected published findings while clearly documenting its methodological scope and remaining verification limitations.
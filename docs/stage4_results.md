# Stage 4 — Baseline Linear Probability Model

## 1. Model Specification

The baseline Linear Probability Model (LPM) is estimated using OLS:

\[call_i = \alpha + \beta white_i + \varepsilon_i\]

The dependent variable is a binary indicator of receiving an employer callback. The treatment variable equals 1 for White-sounding names and 0 for African-American-sounding names.

The model includes no additional controls and uses all 4,870 observations.

## 2. Regression Results

| Variable | Coefficient | Standard Error | t-statistic | p-value |
|---|---:|---:|---:|---:|
| Intercept | 0.064476 | 0.005505 | 11.713 | <0.001 |
| White-sounding name | 0.032033 | 0.007785 | 4.115 | <0.001 |

- R-squared: 0.003
- Observations: 4,870
- Standard errors: Conventional OLS
- 95% CI for treatment coefficient: [0.016771, 0.047295]

## 3. Verification

The OLS treatment coefficient (0.0320328542) matches the directly calculated difference in callback means (0.0320328542) within numerical precision.

The estimated intercept equals the callback rate for African-American-sounding names, while the intercept plus the treatment coefficient equals the callback rate for White-sounding names.

**Verification result: PASS.**

## 4. Interpretation

Resumes assigned White-sounding names received callbacks at a rate approximately 3.20 percentage points higher than resumes assigned African-American-sounding names.

This estimate matches the primary descriptive result reproduced in Stage 3. Its causal interpretation relies on the original randomized field experimental design.

## 5. Limitations and Next Steps

The baseline LPM is a teaching-oriented specification rather than a reproduction of every regression specification in the original paper.

The reported standard errors are conventional OLS standard errors and do not account for heteroskedasticity or within-advertisement dependence.

Subsequent stages will introduce pre-treatment controls, investigate treatment-effect heterogeneity, and compare alternative standard-error estimators.
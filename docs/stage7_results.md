# Stage 7 — Robustness of Statistical Inference

## 1. Objective

This stage evaluates the robustness of statistical inference to alternative standard-error estimators while holding the regression specifications and estimation samples constant.

Three covariance estimators are compared:

- Conventional OLS standard errors
- HC3 heteroskedasticity-robust standard errors
- Cluster-robust standard errors at the employment-advertisement level (`ad_id`)

## 2. Motivation

The dependent variable, `call`, is binary, so the Linear Probability Model (LPM) may exhibit heteroskedasticity.

In addition, multiple résumés were submitted to the same employment advertisement, potentially creating within-advertisement dependence.

The full sample contains 4,870 résumé-level observations associated with 1,323 unique advertisement clusters.

## 3. Model Specifications

Three previously estimated models were revisited:

**M1 — Baseline LPM**

`call ~ white`

**M3 — Full Controls**

`call ~ white + C(city) + C(sex) + h + years_exp + C(education) + computer_skills + special_skills`

**M4 — Quality Interaction**

`call ~ white * h`

All models were estimated using the same 4,870 observations. The regression specifications remained unchanged from the previous stages.

For clustered inference, advertisement-level clustering was applied with finite-sample covariance and degrees-of-freedom corrections.

## 4. Inference Comparison

| Model | Method | Coefficient | SE | p-value | 95% CI (pp) |
|---|---|---:|---:|---:|---|
| M1: Baseline | Conventional | 0.032033 | 0.007785 | <0.001 | [1.68, 4.73] |
| | HC3 | 0.032033 | 0.007787 | <0.001 | [1.68, 4.73] |
| | Clustered | 0.032033 | 0.006195 | <0.001 | [1.99, 4.42] |
| M3: Full Controls | Conventional | 0.031478 | 0.007721 | <0.001 | [1.63, 4.66] |
| | HC3 | 0.031478 | 0.007697 | <0.001 | [1.64, 4.66] |
| | Clustered | 0.031478 | 0.006186 | <0.001 | [1.93, 4.36] |
| M4: Interaction | Conventional | 0.017781 | 0.015566 | 0.2534 | [−1.27, 4.83] |
| | HC3 | 0.017781 | 0.015567 | 0.2534 | [−1.27, 4.83] |
| | Clustered | 0.017781 | 0.011124 | 0.1102 | [−0.40, 3.96] |

*Notes:* The reported coefficients correspond to `white` in M1 and M3 and `white:h` in M4. Confidence intervals are expressed in percentage points. The conventional and HC3 methods use residual degrees of freedom; clustered inference uses advertisement-level degrees-of-freedom adjustments.

## 5. Main Findings

### 5.1 Stability of Point Estimates

The estimated coefficients remained unchanged across the three covariance estimators, confirming that the alternative methods affected statistical uncertainty rather than point estimates.

### 5.2 Primary Treatment Effect

The baseline treatment effect remained statistically significant under all three inference methods.

In M1, the estimated callback-rate difference was 3.20 percentage points. The standard error decreased from 0.007785 under conventional OLS to 0.006195 under advertisement-clustered inference, a reduction of approximately 20.43%.

The fully adjusted model (M3) yielded similar findings. Its estimated treatment effect was 3.15 percentage points and remained statistically significant across all three methods.

### 5.3 Quality Interaction Effect

The estimated interaction coefficient remained positive at 0.017781, corresponding to a difference of approximately 1.78 percentage points in quality-associated callback gaps.

Under conventional OLS inference, the interaction was not statistically significant (p = 0.2534).

Advertisement-clustered standard errors reduced the interaction's estimated standard error by approximately 28.54%, resulting in a smaller p-value (0.1102).

However, the interaction remained statistically insignificant at the 5% level, and its 95% confidence interval continued to include zero.

Thus, the inference methods did not change the conclusion that the evidence is insufficient to establish a difference in quality-associated callback gaps across name groups.

### 5.4 Comparison of Standard-Error Estimators

HC3 standard errors were nearly identical to conventional OLS standard errors across the three models.

In contrast, advertisement-clustered standard errors were approximately 20%–29% smaller than conventional standard errors.

Cluster-robust standard errors are not necessarily larger than conventional standard errors. Their magnitude depends on the covariance structure of the observations within clusters.

The observed reductions should not be interpreted as evidence of a particular within-cluster correlation pattern without further analysis.

## 6. Conclusion

The primary treatment effect was robust to the three statistical inference methods examined. Résumés assigned White-sounding names continued to exhibit significantly higher callback rates than those assigned African-American-sounding names.

The résumé-quality interaction remained statistically insignificant across all three methods.

Overall, the main conclusions from Stages 4–6 were unchanged, although estimated standard errors and confidence intervals varied across inference methods.

Advertisement-clustered inference is emphasized because it accounts for potential dependence among résumés submitted to the same employment advertisement.

## 7. Limitations

The analysis assumes appropriate independence between advertisement clusters and uses asymptotic inference with finite-sample corrections.

Alternative covariance estimators do not address all potential threats to causal identification or external validity.

The results should be interpreted as evidence concerning racial signals conveyed by assigned names in the original experimental setting, rather than applicants' actual race or hiring outcomes.

## 8. Reproducibility

- Analysis script: `src/07_robust_inference.py`
- Output: `outputs/stage7_inference_comparison.csv`
- Sample size: 4,870
- Advertisement clusters: 1,323

All point estimates were verified to be invariant across covariance estimators.
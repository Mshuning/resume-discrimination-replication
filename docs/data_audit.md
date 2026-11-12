
# Data Structure Audit

## 1. Dataset Overview

- Dataset: labor_market_discrimination.csv
- Observations: 4,870
- Variables: 63
- Missing ad_id values: 0
- Unique employment ad identifiers: 1,323

The dataset contains 4,870 resume-level observations associated with 1,323 employment advertisements.

## 2. Advertisement Cluster Structure

| Resumes per ad | Number of ads | Percentage |
|---|---:|---:|
| 2 | 211 | 15.95% |
| 3 | 0 | 0.00% |
| 4 | 1,112 | 84.05% |
| Total | 1,323 | 100.00% |

- Mean cluster size: 3.68
- Standard deviation: 0.73
- Minimum cluster size: 2
- Maximum cluster size: 4

All advertisements have multiple resume observations.

The observed cluster structure should be considered in subsequent statistical analyses.

## 3. Allowed Values

| Variable | Observed values | Result |
|---|---|---|
| race | b, w | PASS |
| call | 0, 1 | PASS |
| h | 0, 1 | PASS |
| l | 0, 1 | PASS |

No missing values were found in these core experimental variables.

## 4. Duplicate Observations

- Exact duplicate occurrences: 0
- Total rows involved in exact duplicates: 0

No exact duplicate observations were detected.

## 5. Missingness

The following variables contain missing values:

| Variable | Missing N | Missing % |
|---|---:|---:|
| school_req | 4,350 | 89.32% |
| branch_sales | 4,262 | 87.52% |
| branch_emp | 4,212 | 86.49% |
| parent_sales | 3,198 | 65.67% |
| parent_emp | 3,148 | 64.64% |
| l_med_hh_inc_emp_zip | 2,962 | 60.82% |
| frac_white_emp_zip | 2,952 | 60.62% |
| frac_black_emp_zip | 2,952 | 60.62% |
| frac_dropout_emp_zip | 2,952 | 60.62% |
| frac_colp_emp_zip | 2,952 | 60.62% |
| l_inc_emp_zip | 2,952 | 60.62% |
| exp_min_req | 2,746 | 56.39% |
| ownership | 1,992 | 40.90% |
| fed | 1,768 | 36.30% |
| frac_dropout | 86 | 1.77% |
| frac_colp | 86 | 1.77% |
| frac_black | 86 | 1.77% |
| frac_white | 86 | 1.77% |
| l_med_hh_inc | 86 | 1.77% |
| l_inc | 86 | 1.77% |

The six geographic variables (frac_dropout, frac_colp, frac_black, frac_white, l_med_hh_inc, and l_inc) are jointly missing in the same 86 observations.

Missing values were documented but not removed.
Their implications for subsequent estimation sample sizes should be examined when specifying regression models.

## 6. Logical Invariant

The following condition was checked: h + l = 1

- Valid observations: 4,870
- Invalid observations: 0

All observations belong to exactly one resume-quality category.

## 7. Overall Audit Conclusion

All required structural checks passed.

- Dataset dimensions are as expected.
- All 1,323 advertisement identifiers are present.
- Core experimental variables contain valid values and no missing observations.
- No exact duplicate rows were detected.
- All observations satisfy h + l = 1.

Several non-core variables have substantial missingness. These variables require careful consideration when selecting regression controls.

No observations were deleted or modified during this audit.

## 8. Generated Outputs

- outputs/stage2_missingness.csv
- outputs/stage2_ad_cluster_sizes.csv

## 9. Audit Script

- src/02_audit_data.py

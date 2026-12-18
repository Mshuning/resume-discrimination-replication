# Resume Discrimination Replication

A replication of Bertrand and Mullainathan (2004), *Are Emily and Greg More Employable Than Lakisha and Jamal? A Field Experiment on Labor Market Discrimination*, published in the American Economic Review.

This project reproduces selected published findings using Python and documents the complete replication workflow, from data provenance verification to statistical inference and reproducibility checks.

## 1. Research Objectives

- Reproduce the main callback-rate difference between resumes assigned White-sounding and African-American-sounding names.
- Examine whether resume quality moderates the callback gap.
- Assess the stability of the estimated callback gap across alternative model specifications and covariance estimators.
- Establish a transparent and reproducible analytical workflow.

## 2. Replication Targets

### Primary Target

Table 1: Overall callback rates and the callback-rate difference between White-sounding and African-American-sounding names.

### Secondary Target

Table 4, Panel A: Callback rates by assigned name group and resume quality.

### Additional Analyses

- Baseline Linear Probability Model (LPM).
- Adjusted LPMs with design and resume-characteristic controls.
- Resume-quality interaction model.
- Heteroskedasticity-robust and advertisement-clustered inference.

See [Replication Plan](docs/00_replication_plan.md) for the prespecified targets, estimands, model specifications, and success criteria.

## 3. Main Findings

### Overall Callback Rates

| Group | Resumes | Callbacks | Published Rate | Reproduced Rate |
|---|---:|---:|---:|---:|
| White-sounding names | 2,435 | 235 | 9.65% | 9.65% |
| African-American-sounding names | 2,435 | 157 | 6.45% | 6.45% |

- Absolute callback-rate difference: 3.20 percentage points.
- Relative callback-rate difference: 49.68%.
- Callback-rate ratio: 1.497.

### Regression and Robust Inference

| Model | Estimated Effect (pp) | Clustered SE (pp) | Clustered p-value |
|---|---:|---:|---:|
| Baseline LPM | 3.2033 | 0.6195 | < 0.001 |
| Fully adjusted LPM | 3.1478 | 0.6186 | < 0.001 |
| Resume-quality interaction | 1.7781 | 1.1124 | 0.1102 |

Standard errors are clustered at the job-advertisement level (1,323 clusters).

The main callback gap remained positive and statistically significant across model specifications and covariance estimators.

All four resume-quality subgroup callback rates matched the published values at the reported precision. However, the interaction between assigned name group and resume quality was not statistically significant at the 5% level under either conventional or advertisement-clustered inference.

## 4. Project Structure

- `data/raw/`: Original datasets (not tracked by Git).
- `docs/`: Replication plans, research documentation, and stage reports.
- `src/`: Python analysis and verification scripts.
- `outputs/`: Generated tables, regression summaries, and execution logs.
- `README.md`: Project overview and reproduction instructions.

## 5. Data Sources

The primary teaching dataset, `labor_market_discrimination.csv`, was provided by the course instructor.

The original Stata dataset, `lakisha_aer.dta`, was obtained from the OpenICPSR replication archive for data provenance verification.

The teaching CSV was verified to be byte-for-byte identical to the publicly available OpenIntro `lakisha.csv` using SHA-256.

After aligning variable names and normalizing missing-value representations, all 63 shared variables matched across all 4,870 observations under the specified comparison criteria.

The two additional variables in the original Stata dataset, `id` and `ad`, were not required for the selected analyses.

Both raw data files must be placed in:

```text
data/raw/
├── labor_market_discrimination.csv
└── lakisha_aer.dta
```

Raw datasets are not modified by the analysis scripts.

See [Data Provenance](docs/data_provenance.md) for detailed source information and verification procedures.

## 6. Software Environment

The replication was developed using:

| Software | Version |
|---|---|
| Python | 3.13.12 |
| pandas | 3.0.1 |
| NumPy | 2.4.3 |
| SciPy | 1.17.1 |
| statsmodels | 0.14.6 |
| matplotlib | 3.11.2 |

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

The software environment is recorded by:

```bash
python src/09_record_environment.py
```

## 7. Reproduction Instructions

All commands below should be executed from the project root directory.

### Standard Rebuild

```bash
python src/10_rebuild.py
```

This command executes the analytical scripts in the prescribed order and regenerates the corresponding outputs.

### Clean Rebuild

```bash
python src/10_rebuild.py --clean
```

The clean rebuild is the recommended procedure for verifying computational reproducibility.

It performs the following operations:

1. Verify the required raw datasets and analysis scripts.
2. Validate the SHA-256 checksum of the primary CSV dataset.
3. Remove designated previously generated output files.
4. Execute the analysis scripts sequentially.
5. Verify the required outputs and key numerical results.
6. Confirm that the primary raw CSV remains unchanged.
7. Record the rebuild results in an execution log.

The clean operation is restricted to designated generated outputs and does not delete raw data or research documentation.

The rebuild log is saved to:

```text
outputs/stage10_rebuild_log.txt
```

### Individual Data Verification

The cross-format data verification can also be executed separately:

```bash
python src/01_compare_sources.py
```

## 8. Analysis Workflow

| Stage | Description |
|---|---|
| 0 | Freeze replication targets and specifications |
| 1 | Verify data provenance and cross-format consistency |
| 2 | Audit the analytical dataset |
| 3 | Reproduce headline descriptive results |
| 4 | Estimate the baseline Linear Probability Model |
| 5 | Add precision controls |
| 6 | Examine resume-quality heterogeneity |
| 7 | Assess alternative covariance estimators |
| 8 | Consolidate replication results |
| 9 | Document deviations and software environment |
| 10 | Conduct a clean rebuild and reproducibility checks |

## 9. Documentation

- [Replication Plan](docs/00_replication_plan.md): Prespecified replication targets and analytical specifications.

- [Data Provenance](docs/data_provenance.md): Data sources, variable mapping, and cross-format verification.

- [Replication Protocol](docs/02_replication_protocol.md): Overall replication methodology and workflow.

- [Replication Deviations](docs/stage9_deviations.md): Methodological differences, numerical discrepancies, and remaining verification limitations.

Additional stage-specific documentation is available in `docs/`.

## 10. Replication Scope and Limitations

This project reproduces selected published results rather than every table and regression specification in the original paper.

The main callback rates and the resume-quality subgroup rates were successfully reproduced at the reported precision.

Small differences were observed in the within-group proportion tests. The precise causes of these differences remain unverified.

The adjusted LPMs, interaction analysis, and alternative covariance estimators represent additional analyses specified in the teaching-oriented replication plan.

## 11. Reference

Bertrand, M., & Mullainathan, S. (2004). Are Emily and Greg More Employable Than Lakisha and Jamal? A Field Experiment on Labor Market Discrimination. *American Economic Review, 94*(4), 991–1013.

https://doi.org/10.1257/0002828042002561
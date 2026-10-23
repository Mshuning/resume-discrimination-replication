# Replication protocol

## Stage 0: Freeze the target

Before opening the data, write down the paper, table or claim to reproduce, sample, treatment, outcome, specification, standard-error choice, and tolerance for numerical agreement.

Target for this module: reproduce the headline callback gap and examine whether higher-quality resumes receive different returns by assigned racial signal.

## Stage 1: Establish provenance

Confirm the downloaded file’s dimensions and record its source. Never modify raw data. Record any difference between the published archive and the teaching mirror.

## Stage 2: Audit structure

Check row count, column count, unique ad identifiers, allowed values for treatment and outcome, duplicate rows, missingness, and logical invariants (`h + l = 1`). Stop if a required invariant fails.

## Stage 3: Reproduce descriptives

Compute treatment-group counts and callback rates. Report both percentage-point and relative differences. Avoid calling a relative difference a percentage-point difference.

## Stage 4: Estimate the baseline effect

Estimate `call = alpha + beta * white + error`. Show algebraically why `beta` equals the difference in means. Report an uncertainty measure and interpret the estimand, not merely the coefficient.

## Stage 5: Add precision controls

Add only pre-treatment resume and design variables: city, sex, resume quality, experience, education, and selected skills. Under successful randomization, controls are for precision, not rescue.

## Stage 6: Explore heterogeneity

Estimate interactions with resume quality. Clearly label this as a secondary analysis. Separate the treatment-effect question from the descriptive question of which resume traits predict callbacks.

## Stage 7: Stress-test inference

Compare conventional and heteroskedasticity-robust standard errors. Discuss dependence among resumes sent to the same ad and estimate ad-clustered standard errors in the supplied Python/Stata scripts.

## Stage 8: Interpret scope

The experiment identifies differential responses to racial signals embedded in names in this study context. It does not identify every mechanism, all employer behavior, or a timeless population-wide discrimination parameter.

## Stage 9: Document deviations

List discrepancies from the original analysis, including data mirror, variable labels, software, missing-value behavior, and specification choices.

## Stage 10: Rebuild from clean state

Delete only generated outputs, then run the master script. A successful reproduction leaves the raw file unchanged and recreates all advertised outputs without manual steps.

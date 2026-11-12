# Resume Discrimination Replication

Replication of Bertrand and Mullainathan (2004), "Are Emily and Greg More Employable Than Lakisha and Jamal?"

## Research Objective

Reproduce the main callback rate difference between resumes assigned White-sounding and African-American-sounding names.

Examine whether resume quality moderates the callback gap.

## Project Structure

- `data/raw/`: Original dataset (not tracked)
- `docs/`: Research documentation
- `src/`: Python analysis scripts
- `outputs/`: Generated tables and figures

## Data

The primary teaching dataset, `labor_market_discrimination.csv`, was provided by the course instructor. 

The original Stata dataset, `lakisha_aer.dta`, was obtained from the OpenICPSR replication archive for data provenance verification. 

Both files should be placed in `data/raw/`. 

See [Data Provenance](docs/data_provenance.md) for source information and verification results.

## Replication Plan

See [Stage 0: Replication Plan](docs/00_replication_plan.md) for the research question, replication targets, estimands, model specifications, and success criteria.

## Data Verification

Run the following script from the project root:

```bash
python src/01_compare_sources.py
```

The script maps variable names, normalizes missing-value representations, and compares the 63 shared variables across both datasets.

## Documentation

- `00_replication_plan.md`: Replication targets and planned analyses.
- `data_provenance.md`: Data sources and cross-format verification.
- `02_replication_protocol.md`: Overall replication workflow.

# Data Provenance

## 1. Local Dataset

- File name: labor_market_discrimination.csv
- Format: CSV
- Location: data/raw/
- Observations: 4,870
- Variables: 63
- File size: 1,418,117 bytes
- SHA-256: b51dced68b34d942c2d62b1616f7953607d8eb63904e735c5e706b312a3f1e15

## 2. Original Research Data Archive

- Original paper: Bertrand & Mullainathan (2004)
- Data repository: OpenICPSR
- Project ID: 116023
- Version: V1
- Archive date: December 6, 2019
- Original data file: lakisha_aer.dta
- Additional file: LICENSE.txt

Official archive:
https://doi.org/10.3886/E116023V1

## 3. Publicly Matching Dataset

- Provider: OpenIntro
- Dataset name: lakisha
- Documented dimensions: 4,870 observations, 63 variables
- Documentation: https://openintro.org/data/index.php?data=lakisha
- The OpenIntro CSV is byte-for-byte identical to the instructor-provided CSV, as verified using SHA-256.

## 4. Data Source Verification

- Immediate source: Course instructor.
- Matching public dataset: OpenIntro, lakisha.csv.
- File size: 1,418,117 bytes.
- SHA-256: b51dced68b34d942c2d62b1616f7953607d8eb63904e735c5e706b312a3f1e15
- SHA-256 comparison: Exact match.
- Conclusion: The instructor-provided CSV and OpenIntro's lakisha.csv are byte-for-byte identical.


## 5. Cross-Format Data Verification

### Reference Dataset

- Original data file: lakisha_aer.dta
- Repository: OpenICPSR
- Project ID: 116023
- Version: V1

### Teaching Dataset

- File name: labor_market_discrimination.csv
- Immediate source: Course instructor
- Public matching version: OpenIntro, lakisha.csv

### Structural Comparison

| Item | CSV | DTA |
|---|---:|---:|
| Observations | 4,870 | 4,870 |
| Variables | 63 | 65 |

- All 63 CSV variables were successfully mapped to corresponding DTA variables.
- Two DTA-only variables: `id` and `ad`.
- Special variable mapping: `ofjobs` -> `n_jobs`.
- Other naming differences mainly involve underscore conventions.

### Value-Level Comparison

- Comparison method: pandas `assert_frame_equal`
- Observation order: Original row order retained.
- Missing values: Blank strings in DTA were normalized to missing values.
- Data types: `check_dtype=False`.
- Numerical tolerance: rtol = 1e-10, atol = 1e-12.

### Verification Result

PASS: All 63 shared variables match across all 4,870 observations under the specified comparison criteria.

No discrepancies were detected in the 63 shared variables.

### Limitations

- The two DTA-only variables (`id` and `ad`) were excluded from the comparison.
- The comparison assumes identical observation ordering.
- Data types were not required to match.
- Numerical values were compared using the specified tolerance.
- The exact transmission path of the teaching dataset has not been established.

## 6. Additional DTA-only Variables

The original DTA file contains two additional variables: `id` and `ad`.

The available variable labels identify these variables only as `ID` and `Ad #`.
Their substantive definitions and intended use could not be established.

Exploratory checks found that:

- `id` contains mixed categorical and numeric-like values.
- `ad` is not a unique identifier.
- The combination of `id` and `ad` does not uniquely identify employment advertisements.
- Each `adid` is associated with exactly one observed `(id, ad)` combination.
- However, some `(id, ad)` combinations are associated with multiple `adid` values.

Both variables were excluded from the teaching dataset and subsequent analysis.
The original DTA file remains unchanged.
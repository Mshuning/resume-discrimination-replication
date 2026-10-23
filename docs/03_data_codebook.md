# Teaching codebook

The raw file contains 4,870 resume-level observations and 63 variables. The source page contains the full documentation. The variables below are the core teaching subset.

| Variable | Meaning | Role |
|---|---|---|
| `call` | 1 if the employer called back | Primary outcome |
| `race` | `w` White-sounding name; `b` African-American-sounding name | Randomized treatment signal |
| `h`, `l` | High- and low-quality resume indicators | Randomized design factor |
| `sex` | `f` or `m` | Assigned applicant characteristic |
| `city` | `c` Chicago; `b` Boston | Design stratum |
| `ad_id` | Employment-ad identifier | Cluster / matching structure |
| `education` | Ordered education category, 0–4 | Resume attribute |
| `years_exp` | Years of experience | Resume attribute |
| `n_jobs` | Number of jobs on resume | Resume attribute |
| `honors` | Honors mentioned | Resume attribute |
| `volunteer` | Volunteer experience mentioned | Resume attribute |
| `military` | Military experience mentioned | Resume attribute |
| `emp_holes` | Employment gaps present | Resume attribute |
| `email` | Email address present | Resume attribute |
| `computer_skills` | Computer skills mentioned | Resume attribute |
| `special_skills` | Special skills mentioned | Resume attribute |
| `kind` | Administrative or sales job | Job category |
| `eoe` | Ad mentions equal opportunity employer | Employer/ad attribute |

## Required checks

- `race` must contain only `b` and `w`.
- `call`, `h`, and `l` must be binary.
- `h + l` should equal 1 for every row.
- `ad_id` repeats because multiple resumes were sent to an ad.
- Text `NA` values must be treated as missing, not as a category or zero.

## Derived variables

- `white = 1[race == "w"]`
- `high_quality = h`
- `callback_pct = 100 * call`


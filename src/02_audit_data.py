# %% 1. Import packages
from pathlib import Path
import pandas as pd

# %% 2. Define project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "labor_market_discrimination.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

if not DATA_PATH.is_file():
    raise FileNotFoundError(DATA_PATH)

# %% 3. Load dataset
df = pd.read_csv(
    DATA_PATH,
    na_values=["NA"],
    keep_default_na=True,
    low_memory=False
)

print("Dataset loaded successfully.")
print("Dimensions:", df.shape)

# Expected dimensions
issues = []

if df.shape != (4870, 63):
    issues.append(f"Unexpected dimensions: {df.shape}")


# %% 4. Check ad identifiers

print("Missing ad_id:", df["ad_id"].isna().sum())

print("Unique ad identifiers:", df["ad_id"].nunique())

# Number of resumes associated with each ad
ad_cluster_sizes = (
    df.dropna(subset=["ad_id"])
    .groupby("ad_id")
    .size()
    .rename("n_resumes")
    .reset_index()
)

print("\nAd cluster size distribution:")
print(ad_cluster_sizes["n_resumes"].describe())

print("\nNumber of ads receiving multiple resumes:", (ad_cluster_sizes["n_resumes"] > 1).sum())

# Save cluster size information
ad_cluster_sizes.to_csv(OUTPUT_DIR / "stage2_ad_cluster_sizes.csv", index=False)

# Distribution of resumes per advertisement
cluster_distribution = (ad_cluster_sizes["n_resumes"].value_counts().sort_index())

print(cluster_distribution)
print("Total resumes:", ad_cluster_sizes["n_resumes"].sum())


# %% 5. Check allowed values

# Check treatment variable
race_allowed = {"b", "w"}
race_observed = set(df["race"].dropna().unique())
print("race values:", race_observed)
race_invalid = race_observed - race_allowed

if race_invalid:
    issues.append(f"Invalid race values: {race_invalid}")

if df["race"].isna().any():
    issues.append("Missing values in race.")

# Check binary variables
binary_vars = ["call", "h", "l"]
binary_numeric = {}

for var in binary_vars:

    numeric = pd.to_numeric(df[var], errors="coerce")
    binary_numeric[var] = numeric

    unparseable = df[var].notna() & numeric.isna()
    invalid = numeric.notna() & ~numeric.isin([0, 1])

    print(f"\n{var} values:", sorted(numeric.dropna().unique()))
    print(f"{var} missing:", numeric.isna().sum())

    if unparseable.any():
        issues.append(f"{var} contains non-numeric values.")

    if invalid.any():
        issues.append(f"{var} contains non-binary values.")

    if numeric.isna().any():
        issues.append(f"{var} contains missing values.")


# %% 6. Check duplicate observations

# Number of duplicate occurrences after the first copy
duplicate_count = df.duplicated().sum()

# Total number of rows involved in duplication
duplicate_rows = df.duplicated(keep=False).sum()

print("Duplicate occurrences:", duplicate_count)
print("Total rows involved in duplicates:", duplicate_rows)

if duplicate_count > 0:
    print("\nExamples of duplicated rows:")
    print(df.loc[df.duplicated(keep=False)].head(10).to_string(index=False))


# %% 7. Missing value audit

missing_summary = pd.DataFrame({
    "variable": df.columns,
    "missing_n": df.isna().sum().values,
    "missing_pct": (
        df.isna().mean().values * 100
    ).round(2)
})

missing_summary = missing_summary.sort_values("missing_pct", ascending=False)

print("Missingness summary:")
print(missing_summary.to_string(index=False))

# Save results
missing_summary.to_csv(OUTPUT_DIR / "stage2_missingness.csv", index=False)

# Check joint missingness
area_vars = ["frac_dropout", "frac_colp", "frac_black", "frac_white", "l_med_hh_inc", "l_inc"]
print(df[area_vars].isna().sum(axis=1).value_counts().sort_index())


# %% 8. Check h + l = 1

h_num = binary_numeric["h"]
l_num = binary_numeric["l"]

quality_valid = (h_num.notna() & l_num.notna() & ((h_num + l_num) == 1))

print("Rows satisfying h + l = 1:", quality_valid.sum())
print("Rows violating h + l = 1:", (~quality_valid).sum())

# %%

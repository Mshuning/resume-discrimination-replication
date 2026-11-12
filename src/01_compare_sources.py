# %% 1. Import packages
from pathlib import Path
import pandas as pd

# %% 2. Define project paths
# Automatically locate the project root
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Define data paths
csv_path = PROJECT_ROOT / "data" / "raw" / "labor_market_discrimination.csv"
dta_path = PROJECT_ROOT / "data" / "raw" / "lakisha_aer.dta"

# Check whether files exist
print("Project root:", PROJECT_ROOT)
print("CSV exists:", csv_path.exists())
print("DTA exists:", dta_path.exists())

# %% 3. Load datasets
# Read datasets
csv_data = pd.read_csv(csv_path, na_values=["NA"])
dta_data = pd.read_stata(dta_path, convert_categoricals=False)

# %% 4. Compare dimensions
print("CSV dimensions:", csv_data.shape)
print("DTA dimensions:", dta_data.shape)

print("\nCSV columns:")
print(csv_data.columns.tolist())

print("\nDTA columns:")
print(dta_data.columns.tolist())

# %% 5. Compare column names
# Compare column names
csv_columns = set(csv_data.columns)
dta_columns = set(dta_data.columns)

print("Columns only in CSV:")
print(sorted(csv_columns - dta_columns))

print("\nColumns only in DTA:")
print(sorted(dta_columns - csv_columns))

# Compare dimensions
print("\nSame number of observations:", len(csv_data) == len(dta_data))
print("Same number of variables:", len(csv_data.columns) == len(dta_data.columns))


# %% 6. Inspect variable labels
# Inspect Stata variable labels
reader = pd.read_stata(dta_path, iterator=True, convert_categoricals=False)

labels = reader.variable_labels()
del reader

for var in ["id", "ad", "ofjobs", "adid"]:
    print(f"{var}: {labels.get(var)}")

# Inspect their values
print("\nSelected DTA variables:")
print(dta_data[["id", "ad", "ofjobs", "adid"]].head(10))

# Check unique values
print("\nUnique values:")
print(dta_data[["id", "ad", "ofjobs", "adid"]].nunique())


# %% 7. Create variable-name mapping
# Normalize CSV variable names by removing underscores
csv_name_map = {col.replace("_", ""): col for col in csv_data.columns}

dta_to_csv = {}

for col in dta_data.columns:

    # Exclude DTA-only variables
    if col in ["id", "ad"]:
        continue

    # Special mapping: ofjobs corresponds to n_jobs
    if col == "ofjobs":
        target = "n_jobs"

    else:
        # Normalize DTA variable name as well
        normalized = col.replace("_", "")

        if normalized not in csv_name_map:
            raise ValueError(f"No matching CSV variable found for DTA variable: {col}")

        target = csv_name_map[normalized]

    dta_to_csv[col] = target


# Check mapping
print("Number of mapped variables:", len(dta_to_csv))
print("\nVariable mapping:")

for dta_col, csv_col in dta_to_csv.items():
    print(f"{dta_col:25} -> {csv_col}")


# Create comparison dataset
dta_compare = (
    dta_data
    .drop(columns=["id", "ad"])
    .rename(columns=dta_to_csv)
)

# Check column correspondence
print("\nCSV columns:", len(csv_data.columns))
print("DTA comparison columns:", len(dta_compare.columns))

print("Missing columns:", set(csv_data.columns) - set(dta_compare.columns))
print("Extra columns:", set(dta_compare.columns) - set(csv_data.columns))


# %% 8. Normalize missing values

def normalize_blank_strings(df):
    df = df.copy()

    for col in df.columns:
        if pd.api.types.is_string_dtype(df[col].dtype):
            df[col] = df[col].replace(
                r"^\s*$",
                pd.NA,
                regex=True
            )

    return df


csv_check = normalize_blank_strings(csv_data)
dta_check = normalize_blank_strings(dta_compare)

# Check missing values
print("CSV exp_min_req missing:", csv_check["exp_min_req"].isna().sum())
print("DTA exp_min_req missing:", dta_check["exp_min_req"].isna().sum())


# %% 9. Compare all 63 variables
from pandas.testing import assert_frame_equal

dta_check = dta_check[csv_check.columns]

assert_frame_equal(
    csv_check.reset_index(drop=True),
    dta_check.reset_index(drop=True),
    check_dtype=False,
    check_exact=False,
    rtol=1e-10,
    atol=1e-12
)

print(f"\nPASS: All {len(csv_check.columns)} shared variables match!")
print(f"All {len(csv_check)} observations match.")

# %% 10. Inspect DTA-only variables
for col in ["id", "ad", "adid"]:
    print(f"\n{'='*40}")
    print(f"Variable: {col}")

    print("Data type:", dta_data[col].dtype)

    print("Unique values:", dta_data[col].nunique())

    print("\nValue counts:")
    print(dta_data[col].value_counts(dropna=False).head(20))

for col in ["id", "ad", "adid"]:
    print(col, "->", labels.get(col))


# %% 11. Investigate relationships among id, ad, and adid

# 1. Check whether id is associated with city
id_city = pd.crosstab(dta_data["id"], dta_data["city"])
id_city["total"] = id_city.sum(axis=1)

print("ID and city relationship:")
print(id_city.sort_values("total", ascending=False).head(15))

# 2. Check how many adid values correspond to each ad
print("\nUnique adid values per ad:")
print(dta_data.groupby("ad")["adid"].nunique().value_counts().sort_index())

# 3. Check how many adid values correspond to each id
print("\nUnique adid values per id:")
print(dta_data.groupby("id")["adid"].nunique().value_counts().sort_index())

# 4. Check whether id + ad identifies adid
pair_table = dta_data[["id", "ad", "adid"]].drop_duplicates()

pair_to_adid = (pair_table.groupby(["id", "ad"])["adid"].nunique())

adid_to_pair = (pair_table.groupby("adid").size())

print("\nNumber of adid values per (id, ad) pair:")
print(pair_to_adid.value_counts().sort_index())

print("\nNumber of (id, ad) pairs per adid:")
print(adid_to_pair.value_counts().sort_index())

print("\nUnique (id, ad) pairs:", len(pair_to_adid))
print("Unique adid values:", dta_data["adid"].nunique())

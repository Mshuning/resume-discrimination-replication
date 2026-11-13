# %% 1. Import packages
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf


# %% 2. Define paths

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "labor_market_discrimination.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# %% 3. Load and validate data

if not DATA_PATH.is_file():
    raise FileNotFoundError(DATA_PATH)

df = pd.read_csv(DATA_PATH, na_values=["NA"])

# Create treatment indicator
df["white"] = df["race"].map({"w": 1, "b": 0})

# Variables required for all three models
required_vars = [
    "call",
    "white",
    "city",
    "sex",
    "h",
    "years_exp",
    "education",
    "computer_skills",
    "special_skills"
]

# Check missingness in selected variables
print("Missing values in selected variables:")
print(df[required_vars].isna().sum())

if df[required_vars].isna().any().any():
    raise ValueError("Missing values found in selected model variables.")

# Verify sample and treatment coding
assert len(df) == 4870
assert set(df["white"].unique()) == {0, 1}

print("\nAnalysis sample:", len(df))


# %% 4. Specify regression models

formulas = {
    "M1_Baseline": ("call ~ white"),

    "M2_Design": ("call ~ white + C(city) + C(sex) + h"),

    "M3_Full": (
        "call ~ white + C(city) + C(sex) + h"
        " + years_exp + C(education)"
        " + computer_skills + special_skills"
    )
}

for name, formula in formulas.items():
    print(f"{name}: {formula}")



# %% 5. Estimate models

models = {}

for name, formula in formulas.items():

    model = smf.ols(formula=formula, data=df).fit()

    # Ensure the same sample is used
    assert int(model.nobs) == 4870

    models[name] = model

    print(f"\n{'='*50}")
    print(name)
    print(f"{'='*50}")
    print(model.summary())


# %% 6. Compare treatment effects

comparison_rows = []

for name, model in models.items():

    ci = model.conf_int().loc["white"]

    comparison_rows.append({
        "model": name,
        "n_obs": int(model.nobs),
        "coef_white": model.params["white"],
        "effect_pp": model.params["white"] * 100,
        "se_white": model.bse["white"],
        "t_stat": model.tvalues["white"],
        "p_value": model.pvalues["white"],
        "ci_lower_pp": ci.iloc[0] * 100,
        "ci_upper_pp": ci.iloc[1] * 100,
        "r_squared": model.rsquared,
        "adj_r_squared": model.rsquared_adj
    })

comparison = pd.DataFrame(comparison_rows)

print("\nTreatment Effect Comparison:")
print(comparison.to_string(index=False))

comparison.to_csv(OUTPUT_DIR / "stage5_model_comparison.csv", index=False)


# %% 7. Evaluate precision changes

se_baseline = models["M1_Baseline"].bse["white"]
se_full = models["M3_Full"].bse["white"]

se_change_pct = (se_full / se_baseline - 1) * 100

coef_baseline = models["M1_Baseline"].params["white"]
coef_full = models["M3_Full"].params["white"]

coef_change_pp = (coef_full - coef_baseline) * 100

print("\nComparison: M3 vs. M1")
print("-----------------------------")

print(
    f"Change in treatment coefficient: "
    f"{coef_change_pp:+.4f} pp"
)

print(
    f"Change in standard error: "
    f"{se_change_pct:+.2f}%"
)

if se_full < se_baseline:
    print("Precision improved under conventional SE.")
elif se_full > se_baseline:
    print("Precision did not improve under conventional SE.")
else:
    print("No change in conventional SE.")


# %% 8. Verify baseline coefficient

baseline_coef = models["M1_Baseline"].params["white"]

group_means = df.groupby("white")["call"].mean()
difference_in_means = (group_means.loc[1] - group_means.loc[0])

assert np.isclose(baseline_coef, difference_in_means, atol=1e-12)

print("PASS: Baseline LPM matches Stage 3 and Stage 4.")


# %% 9. Save regression summaries

summary_path = OUTPUT_DIR / "stage5_regression_summaries.txt"

with open(summary_path, "w", encoding="utf-8") as f:

    for name, model in models.items():
        f.write(f"\n{'='*60}\n")
        f.write(f"{name}\n")
        f.write(f"{'='*60}\n")
        f.write(model.summary().as_text())
        f.write("\n\n")

print("Regression summaries saved.")

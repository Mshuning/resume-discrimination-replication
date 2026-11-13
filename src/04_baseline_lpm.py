# %% 1. Import packages
from pathlib import Path
import pandas as pd
import numpy as np
import statsmodels.api as sm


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


# %% 3. Load dataset

if not DATA_PATH.is_file():
    raise FileNotFoundError(DATA_PATH)

df = pd.read_csv(DATA_PATH, na_values=["NA"])

print("Dataset loaded:", df.shape)


# %% 4. Create treatment variable

df["white"] = df["race"].map({"w": 1, "b": 0})

# Select variables for baseline LPM
analysis_df = df[["call", "white"]].copy()

# Check required variables
assert analysis_df.notna().all().all()

assert set(analysis_df["call"].unique()) == {0, 1}
assert set(analysis_df["white"].unique()) == {0, 1}

print("Analysis sample:", len(analysis_df))

print("\nTreatment distribution:")
print(analysis_df["white"].value_counts().sort_index())



# %% 5. Estimate baseline LPM

# Dependent variable
y = analysis_df["call"]

# Independent variable
X = sm.add_constant(analysis_df["white"])

# Estimate OLS
lpm_model = sm.OLS(y, X).fit()

# Display regression results
print(lpm_model.summary())


# %% 6. Verify coefficient equals difference in means

# Calculate group means directly
group_means = analysis_df.groupby("white")["call"].mean()

mean_black = group_means.loc[0]
mean_white = group_means.loc[1]

difference_in_means = mean_white - mean_black

# Extract OLS estimates
alpha_hat = lpm_model.params["const"]
beta_hat = lpm_model.params["white"]

print("Difference in Means:", difference_in_means)
print("OLS Treatment Coefficient:", beta_hat)

print("\nIntercept:", alpha_hat)
print("White-group predicted callback rate:", alpha_hat + beta_hat)

# Verify mathematical equivalence
assert np.isclose(beta_hat, difference_in_means, atol=1e-12)
assert np.isclose(alpha_hat, mean_black, atol=1e-12)
assert np.isclose(alpha_hat + beta_hat, mean_white, atol=1e-12)

print("\nPASS: OLS coefficient equals difference in means.")


# %% 7. Extract regression statistics

conf_int = lpm_model.conf_int()

regression_results = pd.DataFrame({
    "variable": lpm_model.params.index,
    "coefficient": lpm_model.params.values,
    "std_error": lpm_model.bse.values,
    "t_statistic": lpm_model.tvalues.values,
    "p_value": lpm_model.pvalues.values,
    "ci_lower": conf_int.iloc[:, 0].values,
    "ci_upper": conf_int.iloc[:, 1].values
})

print("\nBaseline LPM Results:")
print(regression_results.to_string(index=False))

regression_results.to_csv(OUTPUT_DIR / "stage4_baseline_lpm.csv", index=False)

# Save full regression summary
with open(
    OUTPUT_DIR / "stage4_baseline_lpm.txt",
    "w",
    encoding="utf-8"
) as f:
    f.write(lpm_model.summary().as_text())


# %% 8. Interpret treatment effect

print("\nInterpretation")
print("-----------------------------")

print(
    f"Intercept: {alpha_hat:.6f} "
    f"({alpha_hat * 100:.2f}%)"
)

print(f"Treatment coefficient: {beta_hat:.6f}")

print(
    f"Treatment effect: {beta_hat * 100:.2f} "
    "percentage points"
)

print(f"P-value: {lpm_model.pvalues['white']:.6f}")

print(
    f"95% CI: "
    f"[{conf_int.loc['white', 0] * 100:.2f}, "
    f"{conf_int.loc['white', 1] * 100:.2f}] pp"
)


# %%

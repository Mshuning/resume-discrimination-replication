# %% 1. Import packages

from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.proportion import proportions_ztest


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


# %% 3. Load and prepare data

if not DATA_PATH.is_file():
    raise FileNotFoundError(DATA_PATH)

df = pd.read_csv(DATA_PATH, na_values=["NA"])

df["white"] = df["race"].map({"w": 1, "b": 0})

required_vars = ["call", "white", "h"]

if df[required_vars].isna().any().any():
    raise ValueError("Missing values in required variables.")

for var in required_vars:
    if not set(df[var].unique()).issubset({0, 1}):
        raise ValueError(f"Invalid binary coding: {var}")

assert len(df) == 4870

print("Analysis sample:", len(df))


# %% 4. Calculate subgroup callback rates

subgroup_summary = (
    df.groupby(["white", "h"])
    .agg(
        n_resumes=("call", "size"),
        callbacks=("call", "sum"),
        callback_rate=("call", "mean")
    )
    .reindex(
        pd.MultiIndex.from_product(
            [[0, 1], [0, 1]], names=["white", "h"]
        )
    )
)

if subgroup_summary.isna().any().any():
    raise ValueError("One or more treatment cells are empty.")

subgroup_summary["callback_rate_pct"] = subgroup_summary["callback_rate"] * 100

print("\nSubgroup Callback Rates:")
print(subgroup_summary)

# Save output
subgroup_summary.to_csv(OUTPUT_DIR / "stage6_subgroup_summary.csv")


# %% 5. Verify published subgroup targets

expected = {
    (0, 0): (1212, 6.19),
    (0, 1): (1223, 6.70),
    (1, 0): (1212, 8.50),
    (1, 1): (1223, 10.79)
}

for key, (expected_n, expected_rate) in expected.items():

    actual_n = subgroup_summary.loc[key, "n_resumes"]
    actual_rate = subgroup_summary.loc[key, "callback_rate_pct"]

    assert actual_n == expected_n
    assert round(actual_rate, 2) == expected_rate

print("PASS: All four subgroup targets match.")


# %% 6. Calculate quality-associated gaps

rates = subgroup_summary["callback_rate"]

# Group-specific callback rates
p_bl = rates.loc[(0, 0)]
p_bh = rates.loc[(0, 1)]

p_wl = rates.loc[(1, 0)]
p_wh = rates.loc[(1, 1)]

# Quality-associated difference within each name group
quality_black = p_bh - p_bl
quality_white = p_wh - p_wl

# Difference in quality-associated gaps
interaction_difference = quality_white - quality_black

# Name-signal gaps within each quality group
name_gap_low = p_wl - p_bl
name_gap_high = p_wh - p_bh

print("\nQuality Returns:")
print(f"African-American group: {quality_black * 100:.4f} pp")
print(f"White group: {quality_white * 100:.4f} pp")

print(
    f"Difference in quality returns: "
    f"{interaction_difference * 100:.4f} pp"
)

print("\nName-signal gaps:")
print(f"Low-quality resumes: {name_gap_low * 100:.4f} pp")
print(f"High-quality resumes: {name_gap_high * 100:.4f} pp")


# %% 7. Estimate interaction model

interaction_model = smf.ols(formula="call ~ white * h", data=df).fit()

print(interaction_model.summary())


# %% 8. Verify interaction coefficient

beta_white = interaction_model.params["white"]
beta_h = interaction_model.params["h"]
beta_interaction = interaction_model.params["white:h"]

assert np.isclose(beta_white, name_gap_low, atol=1e-12)
assert np.isclose(beta_h, quality_black, atol=1e-12)
assert np.isclose(beta_interaction, interaction_difference, atol=1e-12)

print("PASS: Interaction coefficient matches")
print("the difference in quality-associated gaps.")

print(
    f"\nInteraction effect: "
    f"{beta_interaction * 100:.4f} pp"
)

print(
    f"P-value: "
    f"{interaction_model.pvalues['white:h']:.6f}"
)

ci = interaction_model.conf_int().loc["white:h"]

print(
    f"95% CI: "
    f"[{ci.iloc[0] * 100:.4f}, "
    f"{ci.iloc[1] * 100:.4f}] pp"
)


# %% 9. Within-group equality-of-proportions tests

for white, label in [
    (1, "White-sounding"),
    (0, "African-American-sounding")
]:

    high = subgroup_summary.loc[(white, 1)]
    low = subgroup_summary.loc[(white, 0)]

    counts = [high["callbacks"], low["callbacks"]]
    nobs = [high["n_resumes"], low["n_resumes"]]

    z_stat, p_value = proportions_ztest(
        count=counts,
        nobs=nobs,
        alternative="two-sided"
    )

    print(f"\n{label}")
    print(f"Z statistic: {z_stat:.4f}")
    print(f"P-value: {p_value:.6f}")


# %% 10. Save interaction results

conf_int = interaction_model.conf_int()

results = pd.DataFrame({
    "variable": interaction_model.params.index,
    "coefficient": interaction_model.params.values,
    "std_error": interaction_model.bse.values,
    "t_statistic": interaction_model.tvalues.values,
    "p_value": interaction_model.pvalues.values,
    "ci_lower": conf_int.iloc[:, 0].values,
    "ci_upper": conf_int.iloc[:, 1].values
})

results.to_csv(OUTPUT_DIR / "stage6_interaction_regression.csv", index=False)

with open(
    OUTPUT_DIR / "stage6_interaction_summary.txt",
    "w",
    encoding="utf-8"
) as f:
    f.write(interaction_model.summary().as_text())

print("\nStage 6 outputs saved.")


# %%

# %% 1. Import packages

from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf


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


# %% 3. Load and prepare data

if not DATA_PATH.is_file():
    raise FileNotFoundError(DATA_PATH)

df = pd.read_csv(DATA_PATH, na_values=["NA"])

df["white"] = df["race"].map({"w": 1, "b": 0})

required_vars = [
    "call", "white", "h", "ad_id",
    "city", "sex", "years_exp", "education",
    "computer_skills", "special_skills"
]

if df[required_vars].isna().any().any():
    raise ValueError("Missing values in required analysis variables.")

assert len(df) == 4870
assert df["ad_id"].nunique() == 1323

print("Observations:", len(df))
print("Advertisement clusters:", df["ad_id"].nunique())


# %% 4. Define model specifications

specifications = {
    "M1_Baseline": {
        "formula": "call ~ white",
        "target": "white"
    },

    "M3_Full": {
        "formula": (
            "call ~ white + C(city) + C(sex) + h"
            " + years_exp + C(education)"
            " + computer_skills + special_skills"
        ),
        "target": "white"
    },

    "M4_Interaction": {
        "formula": "call ~ white * h",
        "target": "white:h"
    }
}


# %% 5. Estimate OLS models

models = {}

for name, spec in specifications.items():

    model = smf.ols(formula=spec["formula"], data=df).fit()

    assert int(model.nobs) == 4870

    models[name] = model

    print(f"\n{name}")
    print("Formula:", spec["formula"])
    print("N:", int(model.nobs))
    print("Target coefficient:", model.params[spec["target"]])


# %% 6. Compare covariance estimators

inference_results = {}

for name, model in models.items():

    # Conventional OLS inference
    conventional = model

    # HC3 heteroskedasticity-robust inference
    hc3 = model.get_robustcov_results(cov_type="HC3", use_t=True)

    # Match cluster IDs to estimation sample
    row_index = model.model.data.row_labels
    clusters = df.loc[row_index, "ad_id"]

    # Advertisement-clustered inference
    clustered = model.get_robustcov_results(
        cov_type="cluster",
        groups=clusters,
        use_correction=True,
        df_correction=True,
        use_t=True
    )

    inference_results[name] = {
        "Conventional": conventional,
        "HC3": hc3,
        "Clustered_ad_id": clustered
    }

    print(f"\n{name}")
    print("Cluster count:", clusters.nunique())
    print("Covariance estimators calculated.")


# %% 7. Extract inference results

rows = []

for name, methods in inference_results.items():

    target = specifications[name]["target"]

    for method_name, result in methods.items():

        # Locate target coefficient
        variable_names = result.model.exog_names
        index = variable_names.index(target)

        # Convert results to NumPy arrays
        params = np.asarray(result.params)
        std_errors = np.asarray(result.bse)
        t_values = np.asarray(result.tvalues)
        p_values = np.asarray(result.pvalues)
        confidence_intervals = np.asarray(result.conf_int())

        ci = confidence_intervals[index]

        rows.append({
            "model": name,
            "method": method_name,
            "variable": target,
            "coefficient": params[index],
            "effect_pp": params[index] * 100,
            "std_error": std_errors[index],
            "t_stat": t_values[index],
            "p_value": p_values[index],
            "ci_lower_pp": ci[0] * 100,
            "ci_upper_pp": ci[1] * 100,
            "n_obs": int(result.nobs)
        })

comparison = pd.DataFrame(rows)

print("\nRobust Inference Comparison:")
print(comparison.to_string(index=False))

comparison.to_csv(OUTPUT_DIR / "stage7_inference_comparison.csv", index=False)



# %% 8. Verify coefficient invariance

for name, methods in inference_results.items():

    target = specifications[name]["target"]
    expected_coef = models[name].params[target]

    for method_name, result in methods.items():

        index = result.model.exog_names.index(target)

        actual_coef = np.asarray(result.params)[index]

        assert np.isclose(actual_coef, expected_coef, atol=1e-12)

print(
    "PASS: All coefficients remain unchanged "
    "across covariance estimators."
)


# %% 9. Calculate standard error changes

precision_rows = []

for name in specifications:

    subset = comparison[comparison["model"] == name].set_index("method")

    base_se = subset.loc["Conventional", "std_error"]

    for method in ["HC3", "Clustered_ad_id"]:

        new_se = subset.loc[method, "std_error"]

        se_change_pct = (new_se / base_se - 1) * 100

        precision_rows.append({
            "model": name,
            "method": method,
            "se_change_pct": se_change_pct
        })

precision_changes = pd.DataFrame(precision_rows)

print("\nChanges Relative to Conventional SE:")
print(precision_changes.to_string(index=False))


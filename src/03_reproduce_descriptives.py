# %% 1. Import packages
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm


# %% 2. Define paths

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "labor_market_discrimination.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "outputs"
FIGURE_DIR = OUTPUT_DIR / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)


# %% 3. Load dataset

if not DATA_PATH.is_file():
    raise FileNotFoundError(DATA_PATH)

df = pd.read_csv(DATA_PATH, na_values=["NA"])

print("Dataset loaded:", df.shape)


# %% 4. Create treatment indicator

df["white"] = (df["race"] == "w").astype(int)

# Check treatment assignment
print("Treatment distribution:")
print(df["white"].value_counts().sort_index())

print("\nTreatment group labels:")
print("white = 1: White-sounding names")
print("white = 0: African-American-sounding names")


# %% 5. Calculate callback rates by treatment group

group_summary = (
    df.groupby("white")
    .agg(
        n_resumes=("call", "size"),
        callbacks=("call", "sum"),
        callback_rate=("call", "mean")
    )
    .reindex([1, 0])
    .reset_index()
)

# Add group labels
group_summary["name_group"] = (
    group_summary["white"]
    .map({
        1: "White-sounding names",
        0: "African-American-sounding names"
    }))

# Convert callback rates to percentages
group_summary["callback_rate_pct"] = (group_summary["callback_rate"] * 100)

# Arrange columns
group_summary = group_summary[["name_group", "n_resumes", "callbacks", "callback_rate", "callback_rate_pct"]]

print("\nCallback Rate Summary:")
print(group_summary.to_string(index=False))

# Save summary table
group_summary.to_csv(OUTPUT_DIR / "stage3_callback_summary.csv", index=False)


# %% 6. Calculate callback gap

white_group = (
    group_summary[
        group_summary["name_group"] == "White-sounding names"
    ].iloc[0]
)

black_group = (
    group_summary[
        group_summary["name_group"] == "African-American-sounding names"
    ].iloc[0]
)

p_white = white_group["callback_rate"]
p_black = black_group["callback_rate"]

# Absolute difference in percentage points
absolute_difference_pp = (p_white - p_black) * 100

# Relative difference in percentage
relative_difference_pct = ((p_white - p_black) / p_black) * 100

# Callback rate ratio
rate_ratio = p_white / p_black

print("\nPrimary Callback Gap")
print("-----------------------------")

print(f"White callback rate: {p_white * 100:.2f}%")
print(f"Black callback rate: {p_black * 100:.2f}%")

print(
    f"Absolute difference: "
    f"{absolute_difference_pp:.2f} percentage points"
)

print(
    f"Relative difference: "
    f"{relative_difference_pct:.2f}%"
)

print(f"Callback rate ratio: {rate_ratio:.3f}")


# %% 7. Two-sample test of proportions

n_white = int(white_group["n_resumes"])
n_black = int(black_group["n_resumes"])

x_white = int(white_group["callbacks"])
x_black = int(black_group["callbacks"])

# Pooled proportion under the null hypothesis
pooled_rate = ((x_white + x_black) / (n_white + n_black))

# Standard error under H0
se_null = np.sqrt(pooled_rate * (1 - pooled_rate) * (1 / n_white + 1 / n_black))

# Test statistic
z_stat = (p_white - p_black) / se_null

# Two-sided p-value
p_value = 2 * norm.sf(abs(z_stat))

print("Two-sample test of proportions")
print(f"Z statistic: {z_stat:.4f}")
print(f"P-value: {p_value:.6f}")


# %% 8. 95% Confidence Interval

se_difference = np.sqrt(p_white * (1 - p_white) / n_white + p_black * (1 - p_black) / n_black)

z_critical = norm.ppf(0.975)

ci_lower = (p_white - p_black - z_critical * se_difference) * 100

ci_upper = (p_white - p_black + z_critical * se_difference) * 100

print("95% CI for callback-rate difference:")
print(f"Lower bound: {ci_lower:.2f} pp")
print(f"Upper bound: {ci_upper:.2f} pp")


# %% 9. Visualize callback rates

fig, ax = plt.subplots(figsize=(8, 5))
labels = group_summary["name_group"]
rates = group_summary["callback_rate_pct"]
bars = ax.bar(labels, rates, width=0.55)

ax.set_ylabel("Callback Rate (%)")
ax.set_title("Callback Rates by Assigned Name Signal")
ax.set_ylim(0, max(rates) * 1.25)
ax.bar_label(bars, fmt="%.2f%%", padding=4)
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)

plt.xticks(rotation=0)
plt.tight_layout()
fig.savefig(FIGURE_DIR / "stage3_callback_rates.png", dpi=300, bbox_inches="tight")
plt.show()

# %% 10. Save primary result

primary_result = pd.DataFrame({
    "metric": [
        "Absolute difference (pp)",
        "Relative difference (%)",
        "Callback rate ratio",
        "Z statistic",
        "Two-sided p-value",
        "95% CI lower (pp)",
        "95% CI upper (pp)"
    ],
    "value": [
        absolute_difference_pp,
        relative_difference_pct,
        rate_ratio,
        z_stat,
        p_value,
        ci_lower,
        ci_upper
    ]
})

primary_result.to_csv(OUTPUT_DIR / "stage3_primary_result.csv", index=False)

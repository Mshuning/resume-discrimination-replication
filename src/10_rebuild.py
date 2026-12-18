# %% 1. Import packages
import argparse
import hashlib
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd


# %% 2. Project configuration
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
RAW_DIR = PROJECT_ROOT / "data" / "raw"
OUTPUT_DIR = PROJECT_ROOT / "outputs"

CSV_PATH = RAW_DIR / "labor_market_discrimination.csv"
DTA_PATH = RAW_DIR / "lakisha_aer.dta"

EXPECTED_CSV_SHA256 = "b51dced68b34d942c2d62b1616f7953607d8eb63904e735c5e706b312a3f1e15"

# Stages 8 and 9's Markdown files are documents, not executable scripts.
# Stage 9's environment recording script is executable.
STAGE_NUMBERS = [1, 2, 3, 4, 5, 6, 7, 9]

# Edit names here only if your existing scripts use different output names.
EXPECTED_OUTPUTS = [
    "stage2_missingness.csv",
    "stage2_ad_cluster_sizes.csv",
    "stage3_callback_summary.csv",
    "stage3_primary_result.csv",
    "figures/stage3_callback_rates.png",
    "stage4_baseline_lpm.csv",
    "stage4_baseline_lpm.txt",
    "stage5_model_comparison.csv",
    "stage5_regression_summaries.txt",
    "stage6_subgroup_summary.csv",
    "stage6_interaction_regression.csv",
    "stage6_interaction_summary.txt",
    "stage7_inference_comparison.csv",
    "software_environment.txt",
]


# %% 3. Helper functions
def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def find_stage_script(number):
    # Matches filenames such as 02_audit_data.py or 02_audit.py.
    matches = sorted(SRC_DIR.glob(f"{number:02d}_*.py"))
    if len(matches) != 1:
        raise RuntimeError(
            f"Stage {number:02d}: expected exactly one script, "
            f"found {[p.name for p in matches]}."
        )
    return matches[0]


def preflight():
    if not CSV_PATH.is_file():
        raise FileNotFoundError(f"Missing teaching CSV: {CSV_PATH}")
    if not DTA_PATH.is_file():
        raise FileNotFoundError(
            f"Missing original DTA for Stage 1 comparison: {DTA_PATH}"
        )

    actual_hash = sha256_file(CSV_PATH)
    if actual_hash != EXPECTED_CSV_SHA256:
        raise RuntimeError(
            "Raw CSV SHA-256 does not match Stage 1!\n"
            f"Expected: {EXPECTED_CSV_SHA256}\n"
            f"Actual:   {actual_hash}"
        )

    scripts = [find_stage_script(number) for number in STAGE_NUMBERS]
    print("PASS: raw CSV SHA-256 matches Stage 1.")
    print("PASS: required raw data and stage scripts are present.")
    return scripts, actual_hash


def clean_known_outputs():
    deleted = []
    for relative_name in EXPECTED_OUTPUTS:
        path = OUTPUT_DIR / relative_name
        if path.is_file():
            path.unlink()
            deleted.append(relative_name)
    log_file = OUTPUT_DIR / "stage10_rebuild_log.txt"
    if log_file.is_file():
        log_file.unlink()
    print(f"Cleaned {len(deleted)} known generated files.")
    print("Unlisted files in outputs/ were preserved.")


def check_outputs():
    missing = [
        name for name in EXPECTED_OUTPUTS
        if not (OUTPUT_DIR / name).is_file()
        or (OUTPUT_DIR / name).stat().st_size == 0
    ]
    if missing:
        raise RuntimeError(f"Missing or empty generated outputs: {missing}")
    print(f"PASS: all {len(EXPECTED_OUTPUTS)} expected output files exist.")


def check_key_results():
    comparison_path = OUTPUT_DIR / "stage7_inference_comparison.csv"
    table = pd.read_csv(comparison_path)

    required_methods = {"Conventional", "HC3", "Clustered_ad_id"}
    required_models = {
        "M1_Baseline": ("white", 0.03203285420944495),
        "M3_Full": ("white", 0.03147762558366863),
        "M4_Interaction": ("white:h", 0.01778076417617224),
    }

    assert len(table) == 9, "Expected 9 model-inference rows."
    assert set(table["n_obs"]) == {4870}, "Unexpected analysis sample size."

    for model, (variable, expected_coef) in required_models.items():
        subset = table.loc[table["model"] == model]
        assert len(subset) == 3, f"Expected three inference methods for {model}."
        assert set(subset["method"]) == required_methods, model
        assert set(subset["variable"]) == {variable}, model
        assert np.allclose(
            subset["coefficient"].to_numpy(), expected_coef,
            rtol=0, atol=1e-10
        ), f"Unexpected coefficient for {model}."

    assert abs(table.loc[
        (table["model"] == "M1_Baseline") &
        (table["method"] == "Conventional"), "effect_pp"
    ].iloc[0] - 3.2032854209) < 1e-5

    subgroup = pd.read_csv(OUTPUT_DIR / "stage6_subgroup_summary.csv")
    assert len(subgroup) == 4, "Expected four résumé-quality subgroups."
    assert subgroup["n_resumes"].sum() == 4870
    assert subgroup["callbacks"].sum() == 392

    print("PASS: M1, M3, and M4 coefficients match previous results.")
    print("PASS: subgroup totals and analysis sample match previous results.")


# %% 4. Main rebuild workflow
def main():
    parser = argparse.ArgumentParser(description="Rebuild replication outputs.")
    parser.add_argument(
        "--clean", action="store_true",
        help="Remove only the explicitly listed generated files before rebuilding."
    )
    args = parser.parse_args()

    scripts, raw_hash_before = preflight()

    if args.clean:
        clean_known_outputs()
    else:
        print("No cleanup requested; add --clean for a clean rebuild.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    log_path = OUTPUT_DIR / "stage10_rebuild_log.txt"

    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    env["MPLBACKEND"] = "Agg"  # Avoid blocking GUI figures in unattended runs.

    with log_path.open("w", encoding="utf-8") as log:
        for script in scripts:
            print(f"RUN: {script.name}")
            log.write(f"\n{'=' * 60}\nRUN: {script.name}\n{'=' * 60}\n")
            log.flush()

            process = subprocess.run(
                [sys.executable, str(script)],
                cwd=PROJECT_ROOT,
                env=env,
                stdout=log,
                stderr=subprocess.STDOUT,
                check=False,
            )
            if process.returncode != 0:
                print(f"FAIL: {script.name}; see {log_path}")
                raise RuntimeError(
                    f"{script.name} exited with status {process.returncode}."
                )
            print(f"PASS: {script.name}")

    check_outputs()
    check_key_results()

    raw_hash_after = sha256_file(CSV_PATH)
    assert raw_hash_after == raw_hash_before, "Raw CSV changed during rebuild."
    print("PASS: raw CSV was not modified.")
    print("STAGE 10 PASS: clean rebuild completed successfully.")
    print(f"Full execution log: {log_path}")


if __name__ == "__main__":
    main()

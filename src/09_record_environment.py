# %% 1. Import packages

import sys
import pandas as pd
import numpy as np
import scipy
import statsmodels
import matplotlib


# %% 2. Record software versions

print("Software Environment")
print("-" * 40)

print("Python:", sys.version.split()[0])
print("pandas:", pd.__version__)
print("NumPy:", np.__version__)
print("SciPy:", scipy.__version__)
print("statsmodels:", statsmodels.__version__)
print("matplotlib:", matplotlib.__version__)


# %% 3. Save environment information

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

versions = {
    "Python": sys.version.split()[0],
    "pandas": pd.__version__,
    "NumPy": np.__version__,
    "SciPy": scipy.__version__,
    "statsmodels": statsmodels.__version__,
    "matplotlib": matplotlib.__version__
}

with open(
    OUTPUT_DIR / "software_environment.txt",
    "w",
    encoding="utf-8"
) as f:
    for package, version in versions.items():
        f.write(f"{package}: {version}\n")

print("Software environment saved.")


# %%

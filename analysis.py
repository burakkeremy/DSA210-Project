import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from pathlib import Path

# Load the dataset
df = pd.read_csv(
    Path(__file__).parent / "daily_steps.csv",
    sep=None,
    engine="python",
    encoding="utf-8-sig"
)

# Clean column names
df.columns = df.columns.str.strip()

# Convert dates
df["date"] = pd.to_datetime(
    df["date"],
    format="mixed",
    dayfirst=True
)

# Dataset overview
print(df.head())
print(df.shape)
df.info()

# Missing values
print(df.isnull().sum())

# Duplicate dates
print(df["date"].duplicated().sum())

# Descriptive statistics
print(df["steps"].describe())

# Check missing calendar dates
all_dates = pd.date_range(
    df["date"].min(),
    df["date"].max()
)

print("Missing dates:",
      len(all_dates.difference(df["date"])))

# Create a folder for figures
figures = Path(__file__).parent / "figures"
figures.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

# Histogram of daily step counts
plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="steps",
    bins=40,
    kde=True,
    color="steelblue"
)

plt.axvline(
    df["steps"].mean(),
    color="red",
    linestyle="--",
    label="Mean"
)

plt.axvline(
    df["steps"].median(),
    color="green",
    linestyle="--",
    label="Median"
)

plt.title("Distribution of Daily Step Counts")
plt.xlabel("Daily Steps")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()

plt.savefig(
    figures / "step_distribution.png",
    dpi=300
)

plt.show()
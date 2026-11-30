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

# Monthly activity analysis
monthly_steps = df.groupby("month")["steps"].mean()

print("\nAverage daily steps by month:")
print(monthly_steps)

month_names = [
    "Jan", "Feb", "Mar", "Apr",
    "May", "Jun", "Jul", "Aug",
    "Sep", "Oct", "Nov", "Dec"
]

exam_months = [1, 4, 6, 11]

colors = [
    "indianred" if m in exam_months
    else "steelblue"
    for m in monthly_steps.index
]

plt.figure(figsize=(12, 6))

plt.bar(
    monthly_steps.index,
    monthly_steps.values,
    color=colors
)

plt.xticks(range(1, 13), month_names)

plt.axhline(
    df["steps"].mean(),
    color="black",
    linestyle="--",
    label="Overall Average"
)

plt.title("Average Daily Steps by Month")
plt.xlabel("Month")
plt.ylabel("Average Daily Steps")
plt.legend()
plt.tight_layout()

plt.savefig(
    figures / "monthly_steps.png",
    dpi=300
)

plt.show()

# Yearly activity analysis
yearly_steps = df.groupby("year")["steps"].mean()

print("\nAverage daily steps by year:")
print(yearly_steps)

plt.figure(figsize=(10, 6))

plt.plot(
    yearly_steps.index,
    yearly_steps.values,
    marker="o",
    linewidth=2,
    color="steelblue"
)

plt.xticks(yearly_steps.index)

for year, steps in yearly_steps.items():
    plt.annotate(
        f"{steps:.0f}",
        (year, steps),
        xytext=(0, 10),
        textcoords="offset points",
        ha="center"
    )

plt.title("Average Daily Steps by Year")
plt.xlabel("Year")
plt.ylabel("Average Daily Steps")
plt.tight_layout()

plt.savefig(
    figures / "yearly_steps.png",
    dpi=300
)

plt.show()

# Academic period analysis
academic_df = df[
    df["date"] >= "2023-09-01"
].copy()

# Classify academic periods
def classify_period(month):
    if month in [1, 4, 6, 11]:
        return "Exam months"
    elif month in [7, 8]:
        return "Summer break"
    else:
        return "Regular months"

academic_df["period"] = academic_df["month"].apply(
    classify_period
)

# Descriptive statistics by academic period
period_stats = academic_df.groupby("period")["steps"].agg(
    ["count", "mean", "median", "std", "min", "max"]
)

print("\nAcademic period statistics:")
print(period_stats.round(2))

print("\nTotal academic observations:")
print(len(academic_df))

# Box plot comparison of academic periods
period_order = [
    "Exam months",
    "Regular months",
    "Summer break"
]

plt.figure(figsize=(10, 6))

sns.boxplot(
    data=academic_df,
    x="period",
    y="steps",
    order=period_order,
    hue="period",
    palette=["indianred", "steelblue", "seagreen"],
    legend=False
)

plt.title("Daily Step Counts by Academic Period")
plt.xlabel("Academic Period")
plt.ylabel("Daily Steps")
plt.tight_layout()

plt.savefig(
    figures / "academic_period_boxplot.png",
    dpi=300
)

plt.show()

# Hypothesis Testing

exam = academic_df.loc[
    academic_df["period"] == "Exam months", "steps"
]

regular = academic_df.loc[
    academic_df["period"] == "Regular months", "steps"
]

summer = academic_df.loc[
    academic_df["period"] == "Summer break", "steps"
]

alpha = 0.05

# Welch's T-test
t_stat, p_value = stats.ttest_ind(
    exam,
    regular,
    equal_var=False,
    alternative="less"
)

print("\n--- Welch's T-test ---")
print("Exam mean:", round(exam.mean(), 2))
print("Regular mean:", round(regular.mean(), 2))
print("Mean difference:",
      round(exam.mean() - regular.mean(), 2))

print("T-statistic:", round(t_stat, 4))
print("P-value:", round(p_value, 6))

if p_value < alpha:
    print("Reject H0")
else:
    print("Fail to reject H0")


# One-way ANOVA
f_stat, anova_p = stats.f_oneway(
    exam,
    regular,
    summer
)

print("\n--- One-way ANOVA ---")
print("F-statistic:", round(f_stat, 4))
print("P-value:", round(anova_p, 6))

if anova_p < alpha:
    print("Reject H0")
else:
    print("Fail to reject H0")
    
    # Post-hoc pairwise comparisons
comparisons = [
    ("Exam vs Regular", exam, regular),
    ("Exam vs Summer", exam, summer),
    ("Regular vs Summer", regular, summer)
]

print("\n--- Post-hoc Analysis ---")

for name, group1, group2 in comparisons:

    t, p = stats.ttest_ind(
        group1,
        group2,
        equal_var=False
    )

    adjusted_p = min(p * len(comparisons), 1.0)

    print("\nComparison:", name)
    print("T-statistic:", round(t, 4))
    print("Adjusted p-value:", round(adjusted_p, 6))

    if adjusted_p < alpha:
        print("Significant difference")
    else:
        print("No significant difference")
        
        # Robustness check using weekly averages

weekly_df = academic_df.copy()

weekly_df["week"] = (
    weekly_df["date"].dt.to_period("W-SUN")
)

weekly_steps = weekly_df.groupby("week").agg(
    steps=("steps", "mean"),
    period=("period", "first"),
    days=("steps", "count"),
    period_count=("period", "nunique")
)

# Keep complete weeks belonging to one period
weekly_steps = weekly_steps[
    (weekly_steps["days"] == 7) &
    (weekly_steps["period_count"] == 1)
]

weekly_exam = weekly_steps.loc[
    weekly_steps["period"] == "Exam months",
    "steps"
]

weekly_regular = weekly_steps.loc[
    weekly_steps["period"] == "Regular months",
    "steps"
]

weekly_t, weekly_p = stats.ttest_ind(
    weekly_exam,
    weekly_regular,
    equal_var=False,
    alternative="less"
)

print("\n--- Weekly Robustness Check ---")
print("Exam weeks:", len(weekly_exam))
print("Regular weeks:", len(weekly_regular))
print("T-statistic:", round(weekly_t, 4))
print("P-value:", round(weekly_p, 6))

if weekly_p < alpha:
    print("Reject H0")
else:
    print("Fail to reject H0")
"""
Basic Exploratory Data Analysis (EDA) for the IBM HR Employee Attrition dataset.

Run from the project root:
    python src/eda.py
    python src/eda.py --data path/to/WA_Fn-UseC_-HR-Employee-Attrition.csv

Outputs:
    visuals/generated_eda_charts/*.png   (charts)
    reports/eda_findings.md              (all numbers, computed from the real data)

No result is hard-coded: every statistic written to the findings file is
calculated from the CSV you supply.
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # save figures to files; no pop-up windows needed
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA = ROOT / "data" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"
FIG_DIR = ROOT / "visuals" / "generated_eda_charts"
FINDINGS = ROOT / "reports" / "eda_findings.md"

TARGET = "Attrition"
IDENTIFIER = "EmployeeNumber"
# Ordinal survey/rating columns stored as integers (coded levels, not true measurements)
ORDINAL = ["Education", "EnvironmentSatisfaction", "JobInvolvement", "JobLevel",
           "JobSatisfaction", "PerformanceRating", "RelationshipSatisfaction",
           "StockOptionLevel", "WorkLifeBalance"]

sns.set_theme(style="whitegrid")
PAL = ["#4C78A8", "#E45756"]  # No, Yes


def save(fig, name):
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(FIG_DIR / name, dpi=150)
    plt.close(fig)


def classify_columns(df):
    """Split columns into groups using the data itself."""
    constant = [c for c in df.columns if df[c].nunique(dropna=False) == 1]
    ordinal = [c for c in ORDINAL if c in df.columns and c not in constant]
    categorical = [c for c in df.select_dtypes(include=["object", "string"]).columns
                   if c not in constant + [TARGET]]
    numeric = [c for c in df.select_dtypes(include=np.number).columns
               if c not in constant + ordinal + [IDENTIFIER]]
    return constant, ordinal, categorical, numeric


def main(data_path):
    out = []
    w = out.append

    df = pd.read_csv(data_path)
    constant, ordinal, categorical, numeric = classify_columns(df)

    # 1-3. Shape, info, dtypes
    w("# EDA Findings (auto-generated from the dataset)\n")
    w(f"Source file: `{Path(data_path).name}`\n")
    w(f"## 1. Shape\n- Rows: **{df.shape[0]}**, Columns: **{df.shape[1]}**\n")
    w("## 2. Data types\n")
    w(df.dtypes.astype(str).value_counts().rename_axis("dtype").reset_index(name="columns").to_markdown(index=False))
    w("")

    # 4. Missing values
    miss = df.isna().sum()
    w("## 3. Missing values")
    w(f"- Total missing cells: **{int(miss.sum())}**")
    w(f"- Columns with any missing value: **{list(miss[miss > 0].index) or 'none'}**\n")

    # 5. Duplicates
    w("## 4. Duplicates")
    w(f"- Fully duplicated rows: **{int(df.duplicated().sum())}**")
    if IDENTIFIER in df.columns:
        w(f"- Duplicate `{IDENTIFIER}` values: **{int(df[IDENTIFIER].duplicated().sum())}**\n")

    w("## 5. Column groups detected from the data")
    w(f"- Constant columns (no information): `{constant}`")
    w(f"- Identifier: `{IDENTIFIER}`")
    w(f"- Ordinal-coded columns: `{ordinal}`")
    w(f"- Categorical (text) columns: `{categorical}`")
    w(f"- Numeric columns: `{numeric}`\n")

    # 6. Descriptive statistics
    w("## 6. Descriptive statistics (numeric columns)\n")
    w(df[numeric].describe().T.round(2).to_markdown())
    w("")

    # Target distribution
    counts = df[TARGET].value_counts()
    pct = df[TARGET].value_counts(normalize=True).mul(100).round(2)
    w("## 7. Target variable: Attrition")
    w(pd.DataFrame({"count": counts, "percent": pct}).to_markdown())
    if "Yes" in counts and "No" in counts:
        w(f"\n- Imbalance ratio (No : Yes) = **{counts['No'] / counts['Yes']:.2f} : 1**\n")

    fig, ax = plt.subplots(figsize=(5, 4))
    sns.countplot(data=df, x=TARGET, order=["No", "Yes"], hue=TARGET, hue_order=["No", "Yes"],
                  palette=PAL, legend=False, ax=ax)
    for p in ax.patches:
        ax.annotate(int(p.get_height()), (p.get_x() + p.get_width() / 2, p.get_height()),
                    ha="center", va="bottom")
    ax.set_title("Attrition Count")
    save(fig, "01_attrition_count.png")

    fig, ax = plt.subplots(figsize=(5, 4))
    p2 = pct.reindex(["No", "Yes"])
    ax.bar(["No", "Yes"], p2.values, color=PAL)
    ax.set_ylabel("Percent of employees")
    ax.set_title("Attrition Percentage")
    for i, v in enumerate(p2.values):
        ax.text(i, v, f"{v:.1f}%", ha="center", va="bottom")
    save(fig, "02_attrition_percentage.png")

    df["AttritionFlag"] = (df[TARGET] == "Yes").astype(int)

    # Numeric histograms
    n, cols = len(numeric), 4
    rows = int(np.ceil(n / cols))
    fig, axes = plt.subplots(rows, cols, figsize=(16, 3 * rows))
    for ax, c in zip(axes.ravel(), numeric):
        sns.histplot(df[c], bins=25, ax=ax, color=PAL[0])
        ax.set_title(c)
        ax.set_xlabel("")
    for ax in axes.ravel()[n:]:
        ax.axis("off")
    save(fig, "03_numeric_histograms.png")

    skew = df[numeric].skew().round(2).sort_values(ascending=False)
    w("## 8. Skewness of numeric columns (|skew| > 1 means strongly skewed)\n")
    w(skew.to_frame("skew").to_markdown())
    w("")

    w("## 9. Mean of numeric columns by Attrition\n")
    w(df.groupby(TARGET)[numeric].mean().T.round(2).to_markdown())
    w("")

    key_num = [c for c in ["Age", "MonthlyIncome", "YearsAtCompany", "DistanceFromHome"] if c in df.columns]
    fig, axes = plt.subplots(1, len(key_num), figsize=(4 * len(key_num), 4))
    for ax, c in zip(np.atleast_1d(axes), key_num):
        sns.boxplot(data=df, x=TARGET, y=c, order=["No", "Yes"], hue=TARGET,
                    hue_order=["No", "Yes"], palette=PAL, legend=False, ax=ax)
        ax.set_title(f"{c} vs Attrition")
    save(fig, "04_key_numeric_vs_attrition.png")

    # Categorical analysis
    w("## 10. Attrition rate (%) by category\n")
    cat_like = [c for c in categorical + ["JobSatisfaction", "WorkLifeBalance",
                "EnvironmentSatisfaction", "StockOptionLevel"] if c in df.columns]
    for c in cat_like:
        rate = df.groupby(c)["AttritionFlag"].agg(["mean", "count"])
        rate["attrition_rate_%"] = (rate["mean"] * 100).round(2)
        w(f"### {c}\n")
        w(rate[["count", "attrition_rate_%"]].sort_values("attrition_rate_%", ascending=False).to_markdown())
        w("")

    cols = 3
    rows = int(np.ceil(len(categorical) / cols))
    fig, axes = plt.subplots(rows, cols, figsize=(18, 4.5 * rows))
    for ax, c in zip(axes.ravel(), categorical):
        sns.countplot(data=df, y=c, hue=TARGET, order=df[c].value_counts().index,
                      hue_order=["No", "Yes"], palette=PAL, ax=ax)
        ax.set_title(f"{c} by Attrition")
    for ax in axes.ravel()[len(categorical):]:
        ax.axis("off")
    save(fig, "05_categorical_counts_by_attrition.png")

    rate_cols = [c for c in ["OverTime", "JobRole", "MaritalStatus", "Department",
                             "BusinessTravel", "Gender"] if c in df.columns]
    fig, axes = plt.subplots(2, 3, figsize=(18, 9))
    for ax, c in zip(axes.ravel(), rate_cols):
        df.groupby(c)["AttritionFlag"].mean().mul(100).sort_values().plot(kind="barh", ax=ax, color=PAL[1])
        ax.set_xlabel("Attrition rate (%)")
        ax.set_title(f"Attrition rate by {c}")
    for ax in axes.ravel()[len(rate_cols):]:
        ax.axis("off")
    save(fig, "06_attrition_rate_by_category.png")

    sat = [c for c in ["JobSatisfaction", "EnvironmentSatisfaction", "WorkLifeBalance",
                       "JobInvolvement"] if c in df.columns]
    fig, axes = plt.subplots(1, len(sat), figsize=(4.5 * len(sat), 4))
    for ax, c in zip(np.atleast_1d(axes), sat):
        df.groupby(c)["AttritionFlag"].mean().mul(100).plot(kind="bar", ax=ax, color="#F58518")
        ax.set_ylabel("Attrition rate (%)")
        ax.set_title(f"Attrition rate by {c}")
        ax.tick_params(axis="x", rotation=0)
    save(fig, "07_attrition_rate_by_ratings.png")

    if "Age" in df.columns:
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.kdeplot(data=df, x="Age", hue=TARGET, common_norm=False, fill=True,
                    hue_order=["No", "Yes"], palette=PAL, ax=ax)
        ax.set_title("Age distribution by Attrition")
        save(fig, "08_age_density_by_attrition.png")

    # Correlation matrix (constants and ID excluded)
    corr_cols = numeric + ordinal + ["AttritionFlag"]
    corr = df[corr_cols].corr()
    fig, ax = plt.subplots(figsize=(14, 11))
    sns.heatmap(corr, cmap="coolwarm", center=0, vmin=-1, vmax=1, linewidths=0.3, ax=ax)
    ax.set_title("Correlation Heatmap (Pearson; ordinal columns treated as numbers)")
    save(fig, "09_correlation_heatmap.png")

    c_att = corr["AttritionFlag"].drop("AttritionFlag").sort_values()
    w("## 11. Correlation with attrition (Pearson, Attrition Yes = 1)\n")
    w("Correlation is not causation; Pearson r with a binary target is only a rough guide.\n")
    w("Most negative:\n")
    w(c_att.head(8).round(3).to_frame("r").to_markdown())
    w("\nMost positive:\n")
    w(c_att.tail(8).iloc[::-1].round(3).to_frame("r").to_markdown())
    w("")

    upper = corr.where(np.triu(np.ones(corr.shape, dtype=bool), k=1)).stack()
    strong = upper[upper.abs() >= 0.7].sort_values(key=np.abs, ascending=False)
    w("## 12. Feature pairs with |r| >= 0.7 (possible redundancy)\n")
    w(strong.round(3).to_frame("r").to_markdown() if len(strong) else "None found.")
    w("")

    FINDINGS.parent.mkdir(parents=True, exist_ok=True)
    FINDINGS.write_text("\n".join(out), encoding="utf-8")
    print(f"Done.\n  Charts   -> {FIG_DIR}\n  Findings -> {FINDINGS}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=str(DEFAULT_DATA), help="path to the IBM HR CSV")
    args = ap.parse_args()
    if not Path(args.data).exists():
        raise SystemExit(f"Dataset not found at {args.data}. See data/README.md for download steps.")
    main(args.data)

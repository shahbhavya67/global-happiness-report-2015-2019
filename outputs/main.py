
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path
import re


# ==========================================================
# GLOBAL HAPPINESS REPORT ANALYSIS
# Single-file Python project
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
DATA_DIR = PROJECT_DIR / "data"
OUTPUT_DIR = PROJECT_DIR / "outputs"
CHART_DIR = OUTPUT_DIR / "charts"

OUTPUT_DIR.mkdir(exist_ok=True)
CHART_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")


# ==========================================================
# 1. COLUMN STANDARDIZATION
# ==========================================================

COLUMN_MAP = {
    "country": "country",
    "countryorregion": "country",

    "happinessscore": "happiness_score",
    "score": "happiness_score",

    "happinessrank": "happiness_rank",
    "overallrank": "happiness_rank",

    "economygdppercapita": "gdp_per_capita",
    "gdpppercapita": "gdp_per_capita",
    "gdppercapita": "gdp_per_capita",
    "loggedgdppercapita": "gdp_per_capita",

    "family": "social_support",
    "socialsupport": "social_support",

    "healthlifeexpectancy": "life_expectancy",
    "healthylifeexpectancy": "life_expectancy",

    "freedom": "freedom",
    "freedomtomakelifechoices": "freedom",

    "generosity": "generosity",

    "trustgovernmentcorruption": "corruption",
    "perceptionsofcorruption": "corruption",

    "dystopiaresidual": "dystopia_residual",

    "region": "region"
}


def normalize_column(column):
    """Normalize column names to handle different CSV formats."""

    return re.sub(
        r"[^a-z0-9]",
        "",
        str(column).lower()
    )


# ==========================================================
# 2. LOAD ALL FIVE DATASETS
# ==========================================================

def load_datasets():

    print("\n" + "=" * 55)
    print("          LOADING HAPPINESS DATASETS")
    print("=" * 55)

    files = sorted(DATA_DIR.glob("*.csv"))

    if not files:
        raise FileNotFoundError(
            "No CSV files found inside the data folder."
        )

    all_data = []

    for file in files:

        match = re.search(r"(20\d{2})", file.stem)

        if not match:
            print(f"Skipping file without year: {file.name}")
            continue

        year = int(match.group(1))

        df = pd.read_csv(file)

        # Standardize column names
        rename_mapping = {}

        for column in df.columns:

            normalized = normalize_column(column)

            if normalized in COLUMN_MAP:
                rename_mapping[column] = COLUMN_MAP[normalized]

        df.rename(columns=rename_mapping, inplace=True)

        # Check required columns
        required = ["country", "happiness_score"]

        if not all(column in df.columns for column in required):

            raise ValueError(
                f"Required columns missing in {file.name}.\n"
                f"Available columns: {list(df.columns)}"
            )

        df["year"] = year

        all_data.append(df)

        print(
            f"Loaded {file.name}: {len(df)} records"
        )

    if not all_data:
        raise ValueError("No valid datasets found.")

    combined_data = pd.concat(
        all_data,
        ignore_index=True,
        sort=False
    )

    print("\nAll datasets combined successfully!")
    print("Combined shape:", combined_data.shape)

    return combined_data


# ==========================================================
# 3. DATA CLEANING
# ==========================================================

def clean_data(df):

    print("\n" + "=" * 55)
    print("              DATA CLEANING")
    print("=" * 55)

    df = df.copy()

    original_rows = len(df)

    # Clean country names
    df["country"] = (
        df["country"]
        .astype("string")
        .str.strip()
    )

    # Convert numerical columns
    for column in df.columns:

        if column not in ["country", "region"]:

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

    # Remove records missing essential information
    df.dropna(
        subset=["country", "happiness_score"],
        inplace=True
    )

    # Remove empty country names
    df = df[
        df["country"].str.len() > 0
    ].copy()

    # Remove duplicate country-year records
    df.drop_duplicates(
        subset=["country", "year"],
        keep="first",
        inplace=True
    )

    df.reset_index(drop=True, inplace=True)

    removed_rows = original_rows - len(df)

    print("Original rows:", original_rows)
    print("Removed rows:", removed_rows)
    print("Final rows:", len(df))

    print("\nMissing values:")
    print(df.isnull().sum())

    # Export cleaned data
    output_file = OUTPUT_DIR / "cleaned_data.csv"

    df.to_csv(output_file, index=False)

    print("\nCleaned dataset saved:", output_file)

    return df


# ==========================================================
# 4. DATASET OVERVIEW
# ==========================================================

def dataset_overview(df):

    print("\n" + "=" * 55)
    print("              DATASET OVERVIEW")
    print("=" * 55)

    print("\nFirst five records:")
    print(df.head())

    print("\nDataset information:")
    df.info()

    print("\nStatistical summary:")
    print(df.describe())

    print("\nTotal records:", len(df))

    print(
        "Total unique countries:",
        df["country"].nunique()
    )

    print(
        "Years available:",
        sorted(df["year"].dropna().unique())
    )


# ==========================================================
# 5. COUNTRY RANKINGS
# ==========================================================

def country_rankings(df):

    print("\n" + "=" * 55)
    print("              COUNTRY RANKINGS")
    print("=" * 55)

    print("\nTOP 10 HAPPIEST COUNTRIES:")

    top = df.nlargest(
        10,
        "happiness_score"
    )

    print(
        top[["country", "year", "happiness_score"]]
        .to_string(index=False)
    )

    print("\nBOTTOM 10 COUNTRIES:")

    bottom = df.nsmallest(
        10,
        "happiness_score"
    )

    print(
        bottom[["country", "year", "happiness_score"]]
        .to_string(index=False)
    )


# ==========================================================
# 6. STATISTICAL ANALYSIS
# ==========================================================

def statistical_analysis(df):

    print("\n" + "=" * 55)
    print("            STATISTICAL ANALYSIS")
    print("=" * 55)

    scores = df["happiness_score"]

    print("\nHappiness Statistics")

    print("Mean:", round(scores.mean(), 3))
    print("Median:", round(scores.median(), 3))
    print("Minimum:", round(scores.min(), 3))
    print("Maximum:", round(scores.max(), 3))
    print("Standard Deviation:", round(scores.std(), 3))
    print("Variance:", round(scores.var(), 3))

    print("\nFactor Correlations:")

    features = [
        "happiness_score",
        "gdp_per_capita",
        "social_support",
        "life_expectancy",
        "freedom",
        "generosity",
        "corruption"
    ]

    available = [
        feature for feature in features
        if feature in df.columns
    ]

    correlation = df[available].corr()

    print(correlation.round(3))

    if "happiness_score" in correlation.columns:

        print("\nCorrelation with Happiness:")

        happiness_corr = (
            correlation["happiness_score"]
            .drop("happiness_score")
            .sort_values(ascending=False)
        )

        print(happiness_corr.round(3))


# ==========================================================
# 7. YEAR-WISE ANALYSIS
# ==========================================================

def yearly_analysis(df):

    print("\n" + "=" * 55)
    print("              YEAR-WISE ANALYSIS")
    print("=" * 55)

    yearly = (
        df.groupby("year")["happiness_score"]
        .mean()
        .reset_index()
        .sort_values("year")
    )

    print("\nAverage Happiness by Year:")
    print(yearly.to_string(index=False))

    return yearly


# ==========================================================
# 8. VISUALIZATION FUNCTIONS
# ==========================================================

def save_chart(filename):

    plt.tight_layout()

    path = CHART_DIR / filename

    plt.savefig(
        path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("Chart saved:", path)


def create_visualizations(df):

    print("\n" + "=" * 55)
    print("              CREATING CHARTS")
    print("=" * 55)

    # 1. Top 10 happiest countries
    top = df.nlargest(
        10,
        "happiness_score"
    ).sort_values("happiness_score")

    plt.figure(figsize=(10, 6))

    sns.barplot(
        data=top,
        x="happiness_score",
        y="country"
    )

    plt.title("Top 10 Happiest Countries")
    plt.xlabel("Happiness Score")
    plt.ylabel("Country")

    save_chart("top_10_happiest.png")

    # 2. Bottom 10 countries
    bottom = df.nsmallest(
        10,
        "happiness_score"
    ).sort_values("happiness_score", ascending=False)

    plt.figure(figsize=(10, 6))

    sns.barplot(
        data=bottom,
        x="happiness_score",
        y="country"
    )

    plt.title("Bottom 10 Countries by Happiness")
    plt.xlabel("Happiness Score")
    plt.ylabel("Country")

    save_chart("bottom_10_happiest.png")

    # 3. GDP versus happiness
    if "gdp_per_capita" in df.columns:

        plt.figure(figsize=(9, 6))

        sns.regplot(
            data=df,
            x="gdp_per_capita",
            y="happiness_score",
            scatter_kws={"alpha": 0.5}
        )

        plt.title("GDP per Capita vs Happiness")

        save_chart("gdp_vs_happiness.png")

    # 4. Social support versus happiness
    if "social_support" in df.columns:

        plt.figure(figsize=(9, 6))

        sns.regplot(
            data=df,
            x="social_support",
            y="happiness_score",
            scatter_kws={"alpha": 0.5}
        )

        plt.title("Social Support vs Happiness")

        save_chart("social_support_vs_happiness.png")

    # 5. Life expectancy versus happiness
    if "life_expectancy" in df.columns:

        plt.figure(figsize=(9, 6))

        sns.regplot(
            data=df,
            x="life_expectancy",
            y="happiness_score",
            scatter_kws={"alpha": 0.5}
        )

        plt.title("Life Expectancy vs Happiness")

        save_chart("life_expectancy_vs_happiness.png")

    # 6. Correlation heatmap
    features = [
        "happiness_score",
        "gdp_per_capita",
        "social_support",
        "life_expectancy",
        "freedom",
        "generosity",
        "corruption"
    ]

    available = [
        feature for feature in features
        if feature in df.columns
    ]

    if len(available) >= 2:

        correlation = df[available].corr()

        plt.figure(figsize=(11, 8))

        sns.heatmap(
            correlation,
            annot=True,
            cmap="coolwarm",
            fmt=".2f",
            linewidths=0.5
        )

        plt.title("Happiness Factors Correlation Heatmap")

        save_chart("correlation_heatmap.png")

    # 7. Yearly trend
    yearly = (
        df.groupby("year")["happiness_score"]
        .mean()
        .reset_index()
        .sort_values("year")
    )

    plt.figure(figsize=(10, 6))

    sns.lineplot(
        data=yearly,
        x="year",
        y="happiness_score",
        marker="o"
    )

    plt.title("Average Happiness Score by Year")
    plt.xlabel("Year")
    plt.ylabel("Average Happiness Score")

    save_chart("yearly_happiness_trend.png")


# ==========================================================
# 9. MAIN FUNCTION
# ==========================================================

def main():

    print("\n")
    print("*" * 60)
    print("       GLOBAL HAPPINESS REPORT ANALYSIS")
    print("*" * 60)

    try:

        # Step 1: Load datasets
        data = load_datasets()

        # Step 2: Clean data
        data = clean_data(data)

        # Step 3: Dataset overview
        dataset_overview(data)

        # Step 4: Country rankings
        country_rankings(data)

        # Step 5: Statistical analysis
        statistical_analysis(data)

        # Step 6: Year-wise analysis
        yearly_analysis(data)

        # Step 7: Generate charts
        create_visualizations(data)

        print("\n" + "*" * 60)
        print("       PROJECT COMPLETED SUCCESSFULLY!")
        print("*" * 60)

        print("\nCheck the outputs folder for your results.")

    except FileNotFoundError as error:

        print("\nFILE ERROR:", error)

    except ValueError as error:

        print("\nDATA ERROR:", error)

    except Exception as error:

        print("\nUNEXPECTED ERROR:", error)


if __name__ == "__main__":
    main()

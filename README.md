# Global Happiness Report Analysis (2015–2019)

A Python-based data analysis project that explores global happiness trends using the World Happiness Report datasets from 2015 to 2019. The project combines, cleans, analyzes, and visualizes data to understand the factors associated with happiness across different countries.

## Project Overview

The objective of this project is to analyze global happiness scores and investigate how factors such as GDP per capita, social support, healthy life expectancy, freedom, generosity, and perceptions of corruption relate to happiness.

Using Python's data analysis and visualization libraries, this project transforms raw datasets into meaningful insights through statistical analysis, country rankings, year-wise comparisons, and graphical representations.

## Objectives

- Analyze happiness scores across different countries.
- Compare happiness rankings from 2015 to 2019.
- Identify countries with the highest and lowest happiness scores.
- Explore relationships between happiness and contributing factors.
- Understand global happiness trends over five years.
- Generate visualizations to present analytical findings.

## Dataset Information

The project uses five annual datasets:

| Dataset | Year |
|---|---|
| 2015.csv | 2015 |
| 2016.csv | 2016 |
| 2017.csv | 2017 |
| 2018.csv | 2018 |
| 2019.csv | 2019 |

**Total records:** 782 country-level observations across the five datasets.

The datasets contain information about:

- Country
- Happiness Score
- GDP per Capita
- Social Support
- Healthy Life Expectancy
- Freedom
- Generosity
- Perceptions of Corruption

Since column names differ between some yearly datasets, the project includes column normalization to maintain consistency during data processing.

## Technologies Used

- **Python** – Core programming language.
- **Pandas** – Data loading, cleaning, manipulation, and analysis.
- **NumPy** – Numerical operations and statistical calculations.
- **Matplotlib** – Data visualization and chart generation.
- **Seaborn** – Statistical visualizations.
- **Pathlib** – File and directory path management.
- **Regular Expressions (re)** – Column-name normalization.

## Project Functions

The following functions are implemented in `main.py`:

| Function | Description |
|---|---|
| `normalize_column()` | Standardizes column names across different yearly datasets. |
| `load_datasets()` | Loads and combines the five annual CSV datasets. |
| `clean_data()` | Handles data cleaning, missing values, and data preparation. |
| `dataset_overview()` | Provides an overview of the dataset and its structure. |
| `country_rankings()` | Identifies and displays country happiness rankings. |
| `statistical_analysis()` | Performs statistical analysis on happiness-related variables. |
| `yearly_analysis()` | Analyzes happiness trends across different years. |
| `save_chart()` | Saves generated charts to the output directory. |
| `create_visualizations()` | Generates visual representations of the analysis. |
| `main()` | Executes the complete project workflow. |

## Project Workflow

1. Load the five annual CSV datasets.
2. Normalize inconsistent column names.
3. Combine the datasets into a single DataFrame.
4. Clean and prepare the data.
5. Generate an overview of the dataset.
6. Perform statistical analysis.
7. Calculate and examine country rankings.
8. Compare happiness trends across years.
9. Generate and save visualizations.
10. Export the cleaned dataset for further analysis.

## Project Structure

```text
global-happiness-report-analysis/
│
├── data/
│   ├── 2015.csv
│   ├── 2016.csv
│   ├── 2017.csv
│   ├── 2018.csv
│   └── 2019.csv
│
├── outputs/
│   ├── cleaned_data.csv
│   └── charts/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/global-happiness-report-analysis.git
```

**2. Navigate to the project directory**

```bash
cd global-happiness-report-analysis
```

**3. Install the required libraries**

```bash
pip install -r requirements.txt
```

**4. Run the project**

```bash
python main.py
```

The generated cleaned dataset and visualizations will be saved in the `outputs/` directory.

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Working with multiple CSV datasets.
- Data cleaning and preprocessing using Pandas.
- Handling inconsistent dataset structures.
- Performing exploratory data analysis (EDA).
- Applying statistical methods to real-world data.
- Creating visualizations using Matplotlib and Seaborn.
- Organizing and managing a Python data analysis project.
- Using Git and GitHub for project version control.

## Future Improvements

- Develop an interactive dashboard using Streamlit.
- Add country-specific comparison features.
- Implement predictive analysis using machine learning.
- Improve visualizations with interactive charts.
- Expand the analysis with more recent happiness datasets.

## Author

**Bhavya**

AI/ML Student | Exploring Python, Data Analytics, and Artificial Intelligence

GitHub: https://github.com/shahbhavya67

---

*This project was developed as a practical exploration of data analysis and visualization using real-world datasets.*

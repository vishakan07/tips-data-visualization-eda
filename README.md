# Data Visualization and Exploratory Data Analysis Using Python

## Project Overview
This project is a beginner-friendly, professional data visualization and exploratory data analysis (EDA) solution built with Python. It uses the real Seaborn `tips` dataset to turn raw transaction records into clear visual insights.

The project demonstrates a complete workflow:
- load a real dataset,
- inspect and validate data quality,
- perform exploratory analysis,
- create multiple chart types for different analytical questions,
- calculate correlations,
- build a combined dashboard,
- explain findings with evidence-based takeaways.

## Problem Statement
Restaurant transaction data contains useful information (bill amount, tips, day, time, party size, customer attributes), but raw tables are difficult to interpret quickly. The challenge is to transform this raw data into meaningful visual insights that help answer practical questions such as spending patterns, tipping behavior, variability, and relationships between numerical variables.

## Objectives
- Load and inspect the Seaborn `tips` dataset.
- Perform exploratory data analysis (EDA) with data quality checks.
- Create 5 required visualizations (histogram, bar chart, box plot, scatter plot, correlation heatmap).
- Build a professional 2x2 dashboard.
- Compute correlations and identify the strongest relationship.
- Provide simple, honest interpretations and one-line takeaways for every chart.
- Deliver a reproducible project with script + notebook + documentation.

## Technologies Used
- **Python 3.10+** (developed/tested with Python 3.13 in this workspace)
- **Pandas** (data loading, grouping, summary statistics, correlations)
- **NumPy** (numerical support)
- **Matplotlib** (plotting and dashboard layout)
- **Seaborn** (statistical charts and styling)
- **Jupyter Notebook** (interactive analysis and documentation)

## Dataset Information
**Dataset:** `tips` (built-in Seaborn dataset)  
**Load command:** `sns.load_dataset("tips")`

| Column | Type | Description |
|---|---|---|
| `total_bill` | Numeric | Total restaurant bill (USD) |
| `tip` | Numeric | Tip amount (USD) |
| `sex` | Categorical | Payer sex (`Male`, `Female`) |
| `smoker` | Categorical | Smoker in party (`Yes`, `No`) |
| `day` | Categorical | Day of week (`Thur`, `Fri`, `Sat`, `Sun`) |
| `time` | Categorical | Meal time (`Lunch`, `Dinner`) |
| `size` | Numeric | Party size |

**Rows:** 244  
**Columns:** 7  
**Data quality (verified):** 0 missing values, 0 duplicate rows

## Project Structure
```text
Data-Visualization-Project/
    data/
        README.md
    notebooks/
        data_visualization.ipynb
    src/
        __init__.py
        data_analysis.py
        visualization.py
    outputs/
        histogram.png
        bar_chart.png
        box_plot.png
        scatter_plot.png
        correlation_heatmap.png
        tips_overview.png
    README.md
    requirements.txt
    main.py
    .gitignore
```

## Installation Instructions
### 1. Prerequisites
- Python 3.10 or higher
- `pip` available in your Python environment

### 2. (Recommended) Create and activate a virtual environment
**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

## Execution Instructions
### Run the full analysis + chart generation script
From the `Data-Visualization-Project` folder:
```bash
python main.py
```

This will:
- load and validate the dataset,
- print EDA results and interpretations in the terminal,
- generate all required charts,
- save images to the `outputs/` folder.

### Run the Jupyter Notebook
```bash
jupyter notebook notebooks/data_visualization.ipynb
```
Then run all cells (Kernel -> Restart & Run All) to reproduce the analysis and visuals.

## Visualization Descriptions (and Questions Answered)
### 1. Histogram (`outputs/histogram.png`)
- **Question:** How are total bill values distributed?
- **What it shows:** Frequency distribution of `total_bill` with mean/median reference lines.
- **Why this chart:** Histograms are best for understanding distribution shape (spread, skew, common ranges).

### 2. Bar Chart (`outputs/bar_chart.png`)
- **Question:** Which day has the highest average tip?
- **What it shows:** Average `tip` by `day`.
- **Why this chart:** Bar charts are ideal for comparing aggregated values across categories.

### 3. Box Plot (`outputs/box_plot.png`)
- **Question:** How does tip variability differ by day?
- **What it shows:** Median, quartiles, spread, and outliers of `tip` by `day`.
- **Why this chart:** Box plots reveal variability and outliers that averages can hide.

### 4. Scatter Plot (`outputs/scatter_plot.png`)
- **Question:** Is there a relationship between total bill and tip? Does meal time provide context?
- **What it shows:** `total_bill` vs `tip` with `time` as hue and a trend line.
- **Why this chart:** Scatter plots are best for examining relationships between two numerical variables.

### 5. Correlation Heatmap (`outputs/correlation_heatmap.png`)
- **Question:** Which numerical variables are most strongly related?
- **What it shows:** Correlation matrix for `total_bill`, `tip`, and `size` (annotated).
- **Why this chart:** Heatmaps make correlation strength/direction easy to compare at a glance.

### 6. Combined Dashboard (`outputs/tips_overview.png`)
- **Layout:** 2 rows x 2 columns
- **Includes:** Histogram, Box Plot, Scatter Plot, Correlation Heatmap
- **Purpose:** A one-page visual summary for quick reporting.

## Generated Chart Previews
### Histogram
![Histogram](outputs/histogram.png)

### Bar Chart
![Bar Chart](outputs/bar_chart.png)

### Box Plot
![Box Plot](outputs/box_plot.png)

### Scatter Plot
![Scatter Plot](outputs/scatter_plot.png)

### Correlation Heatmap
![Correlation Heatmap](outputs/correlation_heatmap.png)

### Combined Dashboard (2x2)
![Tips Dashboard](outputs/tips_overview.png)

## Key Findings (Calculated from the Dataset)
- The dataset contains **244 records** and **7 columns** with **no missing values** and **no duplicate rows**.
- **Total bill distribution** is right-skewed: mean **$19.79**, median **$17.80**, range **$3.07-$50.81**.
- **Tip distribution** is also right-skewed: mean **$3.00**, median **$2.90**, range **$1.00-$10.00**.
- **Highest average tip by day** is **Sunday ($3.26)**; lowest is **Friday ($2.73)** (sample comparison).
- **Tip variability** is wider on weekend days, with more high-tip outliers (visible in the box plot).
- **Total bill and tip** have the strongest positive correlation (**r = 0.68**), indicating association (not causation).
- **Average total bill** is higher at **Dinner ($20.80)** than **Lunch ($17.17)** in this sample.

## One-Line Takeaways (Per Chart)
- **Histogram:** Most bills fall in the $10-$20 range, with a right-skewed tail of higher bills.
- **Bar chart:** Sunday has the highest average tip, but differences across days are moderate.
- **Box plot:** Weekend tips show greater variability and more high-value outliers than weekdays.
- **Scatter plot:** Higher bills generally pair with higher tips (positive association), especially at higher dinner bills.
- **Correlation heatmap:** `total_bill` and `tip` are the strongest correlated numeric pair (r ≈ 0.68), which indicates association, not causation.

## Conclusion
This project demonstrates a complete, reproducible EDA and visualization workflow using a real dataset. By combining summary statistics with multiple chart types, we gain a clearer and more reliable understanding of tipping behavior than by looking at raw numbers alone. The results show meaningful patterns (right-skewed spending, moderate day-to-day tip differences, and a positive bill-tip relationship), while also reinforcing an important data lesson: **correlation does not imply causation**.

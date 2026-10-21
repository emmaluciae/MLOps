# MLOps Assignment: Data Versioning, Differential Privacy, Reporting, and Lineage

## Overview

This assignment explores two areas of Machine Learning Operations (MLOps):

- **Part A:** Dataset versioning using DVC and Git LFS, exploratory data analysis, regression modeling, code linting, and differential privacy.
- **Part B:** Descriptive reporting using the UCI Online Retail dataset and data lineage tracking with dbt Core and DuckDB.

The repository contains four Jupyter notebooks, versioning configuration files, reporting outputs, dbt SQL models, and a five-slide PowerPoint presentation.

## Project Structure

```text
data-versioning-assignment/
├── data/                     # DVC-managed athletes dataset
├── lfs_active/               # Git LFS-managed athletes dataset
├── lineage/
│   └── retail_lineage/       # dbt project and SQL models
├── notebooks/
│   ├── 01_data_preparation.ipynb
│   ├── 02_eda_and_regression.ipynb
│   ├── 03_differential_privacy.ipynb
│   └── 04_reporting_and_lineage.ipynb
├── reporting_data/
│   ├── raw/                  # Original Online Retail ZIP
│   ├── processed/            # Generated cleaned dataset
│   └── reports/              # Reporting tables and charts
├── results/                  # Model evaluation results
├── scripts/
│   └── create_slides.py
├── slides/
│   └── MLOps_Assignment_Presentation.pptx
└── README.md
```

## Part A: Data Versioning and Modeling

### Dataset Preparation

The athletes dataset was processed into two versions:

- **Version 1:** Original dataset, containing 423,006 records.
- **Version 2:** Cleaned dataset, containing 30,015 records.

The prediction target was:

`total_lift = deadlift + candj + snatch + backsq`

The dataset was split into training and testing subsets using an 80/20 split.

### Versioning Tools

**DVC**

- Versioned the dataset using `.dvc` metadata files.
- Used a local DVC cache and remote storage.
- Demonstrated switching between dataset versions.

**Git LFS**

- Tracked large CSV files using Git LFS pointers.
- Created separate Git commits for dataset versions.
- Demonstrated switching between versions through Git.

Both tools were evaluated for setup complexity, version management, and reproducibility.

### Baseline Regression Results

A Ridge regression model was evaluated on both dataset versions.

| Metric | Version 1 | Version 2 |
|---|---:|---:|
| MAE | 25,533.08 | 114.10 |
| RMSE | 2,627,063.99 | 148.31 |
| R² | -416.8260 | 0.7172 |

Cleaning substantially improved model performance.

### Differential Privacy

A neural network was trained with and without differential privacy on the cleaned dataset.

| Metric | Non-DP Model | DP Model |
|---|---:|---:|
| MAE | 111.27 | 113.03 |
| RMSE | 144.72 | 147.62 |
| R² | 0.7307 | 0.7198 |

The DP-SGD configuration used:

- Noise multiplier: 1.1
- Gradient clipping norm: 1.0
- Batch size: 128
- Training epochs: 10
- Reported privacy budget: ε ≈ 15.93
- Delta: 1/24,012

Differential privacy introduced a modest reduction in predictive accuracy.

### Code Quality

Ruff was used to lint the Part A notebooks. Initial import-order warnings were corrected, and the final linting check passed.

## Part B: Descriptive Reporting and Data Lineage

### Dataset

The UCI Online Retail dataset contains transactional records from December 2010 through December 2011.

The reporting notebook performs data cleaning, creates revenue-related features, and produces descriptive reporting tables and visualizations.

After cleaning, the dataset contained **524,878 positive-sales records**.

### Reporting Findings

- Total positive-sales revenue: approximately **£10.64 million**.
- Highest monthly revenue: **November 2011**, approximately £1.50 million.
- United Kingdom revenue contribution: **84.59%**.
- Highest-revenue merchandise item: **Regency Cakestand 3 Tier**, approximately £174,157.

Cancelled and nonpositive transactions were excluded. December 2011 is an incomplete month.

### Data Lineage

Data lineage was implemented using **dbt Core and DuckDB**.

The workflow is:

1. Load the original UCI Online Retail dataset.
2. Clean and transform the data using Python.
3. Save the cleaned transactions to CSV.
4. Load the cleaned data into DuckDB.
5. Run dbt models to create a staging table and three reporting tables.

The dbt lineage graph tracks these transformations:

`retail_data.retail_sales_clean → stg_retail_sales → monthly_sales / product_sales / country_sales`

The lineage visualization is saved as `slides/retail_lineage_graph.png`.

## Reproducing the Analysis

### Python Dependencies

The project uses Python and packages including:

- pandas, NumPy, matplotlib
- scikit-learn
- TensorFlow and TensorFlow Privacy
- DVC and Git LFS
- Ruff
- dbt Core and dbt-duckdb
- python-pptx

Install compatible versions of these packages in a Python environment before running the notebooks.

### Part A

1. Clone the repository and install Git LFS and DVC.
2. Run `git lfs pull` to retrieve the Git LFS-managed dataset files.
3. Restore the DVC-managed dataset using the configured DVC storage, if available.
4. Run the notebooks in numerical order, starting with `01_data_preparation.ipynb`.

**Note:** The DVC remote used for this assignment is local to the original development machine. A fresh clone will need access to that storage or a separately provided dataset copy to reproduce the DVC workflow.

### Part B

1. Run `notebooks/04_reporting_and_lineage.ipynb` to regenerate the cleaned retail CSV and reporting outputs.
2. Load `reporting_data/processed/retail_sales_clean.csv` into a DuckDB table named `retail_sales_clean` using the database configured for the dbt project.
3. Navigate to `lineage/retail_lineage`.
4. Run `dbt run` to rebuild the reporting models.
5. Run `dbt docs generate` followed by `dbt docs serve` to inspect the lineage graph.

The generated cleaned CSV, DuckDB database, and dbt build artifacts are excluded from Git because they can be recreated.

## Deliverables

- Four Jupyter notebooks
- DVC and Git LFS versioning files
- Model comparison results
- Reporting CSVs and charts
- dbt project and SQL models
- Data lineage screenshot
- Five-slide PowerPoint presentation

**Presentation:** `slides/MLOps_Assignment_Presentation.pptx`
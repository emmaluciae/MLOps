# CrossFit Athlete Performance Prediction - MLOps Feature Store Assignment

## Project Overview

This project demonstrates an MLOps workflow using Feast for feature management, MLflow for experiment tracking, and CodeCarbon for estimating carbon emissions.

The objective is to predict a CrossFit athlete's total lifting performance using demographic and physical characteristics, and evaluate whether additional engineered features improve model performance.

## Dataset

The project uses a cleaned version of the CrossFit athletes dataset containing 30,015 records.

The prediction target, `total_lift`, is calculated as the sum of:

- Deadlift
- Clean and jerk
- Snatch
- Back squat

These individual lifting measurements are excluded from the predictor features to prevent target leakage.

Synthetic athlete IDs and event timestamps are created for Feast compatibility because the source data does not provide suitable historical identifiers and timestamps.

## Feature Store

Feast manages two versions of the athlete features.

| Feature version | Features |
|---|---|
| V1 — Baseline | `age`, `height`, `weight`, `gender` |
| V2 — Engineered | All V1 features plus `bmi`, `age_squared`, `weight_height` |

BMI is calculated using height in inches and weight in pounds. Implausible BMI values are treated as missing and handled by the model preprocessing pipeline.

The Feast feature repository is located in `feature_repo/`. Both feature versions are registered as FeatureViews and retrieved using Feast's historical feature retrieval functionality.

## Model and Experiment Tracking

The project uses Ridge regression with a scikit-learn preprocessing pipeline.

Numeric features are imputed using the training-set median and standardized. Categorical features are imputed and one-hot encoded.

Four experiments are evaluated using a consistent 80/20 train-test split with `random_state=42`.

| Experiment | Feature version | Ridge alpha |
|---|---|---|
| 1 | V1 | 1.0 |
| 2 | V1 | 10.0 |
| 3 | V2 | 1.0 |
| 4 | V2 | 10.0 |

MLflow tracks model parameters, performance metrics, model artifacts, and estimated carbon emissions.

## Results

| Experiment | MAE | RMSE | R² |
|---|---:|---:|---:|
| V1, alpha=1 | 136.752 | 175.475 | 0.608743 |
| V1, alpha=10 | 136.751 | 175.477 | 0.608735 |
| V2, alpha=1 | 136.383 | 175.050 | 0.610636 |
| V2, alpha=10 | 136.373 | 175.052 | 0.610628 |

The engineered feature version improved predictive performance slightly compared with the baseline. V2 with alpha=10 achieved the lowest MAE, while V2 with alpha=1 achieved the lowest RMSE and highest R².

Changing the regularization parameter had little effect on performance.

Actual-versus-predicted and residual plots indicate that the models tend to overpredict lower lifting totals and underpredict higher lifting totals.

## Carbon Emissions

CodeCarbon estimates emissions for each experiment. The recorded emissions are extremely small and vary across runs, making them unsuitable for strong conclusions about which feature version is more energy-efficient.

Execution time is also recorded, although it includes measurement overhead.

## Project Structure

```text
feature-store-assignment/
├── data/
│   ├── athletes_v2.csv
│   ├── features/
│   └── training/
├── feature_repo/
│   ├── athlete_features.py
│   └── feature_store.yaml
├── notebooks/
│   ├── 01_feature_engineering.ipynb
│   ├── 02_feature_store.ipynb
│   ├── 03_mlflow_experiments.ipynb
│   └── 04_experiment_comparison.ipynb
├── results/
│   ├── experiment_results.csv
│   ├── model_performance_comparison.png
│   ├── actual_vs_predicted.png
│   ├── residual_comparison.png
│   └── carbon_and_time_comparison.png
├── requirements.txt
├── .gitignore
└── README.md
```

## Reproducing the Project

1. Use Python 3.11 and install the dependencies in `requirements.txt`.
2. Open the project in VS Code with Jupyter support.
3. Run `01_feature_engineering.ipynb` to generate the feature and label Parquet files from `data/athletes_v2.csv`.
4. Run `02_feature_store.ipynb` to register the Feast feature definitions and retrieve historical training datasets.
5. Run `03_mlflow_experiments.ipynb` to execute the four experiments and log their results.
6. Run `04_experiment_comparison.ipynb` to generate comparison tables, visualizations, and conclusions.

Feast registry and online-store database files, MLflow tracking databases, and generated model artifacts are stored locally and excluded from Git using `.gitignore`.

## Tools

Python, pandas, NumPy, scikit-learn, Feast, MLflow, CodeCarbon, Matplotlib, Seaborn, and Jupyter.
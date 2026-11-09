# AutoML Model Selection and Comparison

## Overview

This assignment explores automated machine learning (AutoML) for predicting athlete total lifting performance using two Python-based frameworks:

- **FLAML:** Automated model selection and hyperparameter optimization.
- **H2O AutoML:** Automated training and comparison of multiple machine learning algorithms.

The experiments compare predictive accuracy, feature importance, and model execution speed. Results are also compared against the Ridge Regression baseline developed in the previous data-versioning assignment.

## Dataset

The project uses the same cleaned athletes dataset (v2) from the data-versioning and feature-store assignments.

- **Target:** `total_lift`
- **Training observations:** 19,209
- **Validation observations:** 4,803
- **Test observations:** 6,003
- **Predictor features:** 10

Predictor variables:

`region`, `gender`, `age`, `height`, `weight`, `eat`, `background`, `experience`, `schedule`, `howlong`

The individual lift columns (`candj`, `snatch`, `deadlift`, and `backsq`) are excluded from prediction to avoid target leakage.

## Project Structure

```text
automl-assignment/
├── notebooks/
│   └── 01_automl_comparison.ipynb
├── results/
│   ├── flaml_all.log
│   ├── flaml_top3.log
│   ├── flaml_feature_importance.csv
│   ├── flaml_final_rankings.csv
│   ├── flaml_speed_comparison.csv
│   ├── h2o_all_leaderboard.csv
│   ├── h2o_top3_leaderboard.csv
│   ├── h2o_feature_importance.csv
│   └── ridge_flaml_validation_comparison.csv
└── README.md
```

The notebook reuses the dataset from the existing `data-versioning-assignment` directory in the same repository.

## Tools and Dependencies

- Python 3.11
- FLAML 2.8.0
- H2O 3.46.0.12
- Java 17 (required for H2O)
- LightGBM
- scikit-learn
- pandas
- NumPy
- matplotlib
- Jupyter Notebook

The experiments were conducted locally using VS Code and the existing `mlops-feast` Conda environment.

## Running the Notebook

1. Clone the MLOps repository.
2. Ensure the cleaned athletes dataset from the data-versioning assignment is available.
3. Activate a compatible Python environment.
4. Install the required Python packages.
5. Ensure Java 17 is installed and accessible to the Jupyter kernel.
6. Open `notebooks/01_automl_comparison.ipynb` in VS Code or Jupyter.
7. Run the notebook cells in order.

Example installation command:

```bash
python -m pip install flaml[automl] h2o lightgbm scikit-learn pandas numpy matplotlib jupyter
```

H2O requires a local Java runtime. The notebook includes configuration to locate Java inside the Conda environment before initializing H2O.

Each AutoML experiment uses a 300-second search budget.

## AutoML Experiments

Four experiments were conducted:

1. FLAML using all 10 predictor features.
2. FLAML using its three highest-ranked features.
3. H2O AutoML using all 10 predictor features.
4. H2O AutoML using its three highest-ranked features.

The same training and validation observations were used across experiments.

### Model Performance

| Framework | Feature Set | Best Model | Validation RMSE |
|---|---|---|---:|
| FLAML | All 10 features | LightGBM | 138.66 |
| FLAML | Top 3 features | LightGBM | 254.01 |
| H2O | All 10 features | GBM | 140.10 |
| H2O | Top 3 features | GBM | 164.38 |

Lower RMSE indicates better predictive performance.

FLAML LightGBM achieved the lowest validation RMSE overall.

### Feature Importance

**FLAML — Top Five Features**

1. `howlong`
2. `experience`
3. `schedule`
4. `eat`
5. `region`

**H2O — Top Five Features**

1. `gender`
2. `weight`
3. `experience`
4. `schedule`
5. `background`

The frameworks identified different feature rankings. Each reduced-feature experiment used the three highest-ranked predictors from its respective framework.

Feature importance depends on the model and importance calculation method and does not establish causation.

## Comparison with Part A

The original Ridge Regression baseline was reconstructed using the same training and validation observations as the FLAML experiment.

| Model | Validation RMSE | Training / Trial Time |
|---|---:|---:|
| Ridge Regression | 147.12 | 0.075 seconds |
| FLAML LightGBM | 138.66 | 0.893 seconds |

FLAML improved validation RMSE by approximately 5.75% compared with Ridge Regression.

The timing values use different measurement methods: Ridge's time includes standalone preprocessing and fitting, whereas FLAML's logged trial time represents an AutoML trial. They should not be interpreted as an exact like-for-like speed comparison.

The complete FLAML search required approximately five minutes.

## Key Findings

- Gradient-boosted models achieved the strongest validation performance in both frameworks.
- Using all 10 features produced lower validation errors than using only three features.
- FLAML achieved the lowest overall validation RMSE.
- H2O retained more predictive accuracy in its reduced-feature experiment, although the two frameworks used different three-feature subsets.
- The fastest FLAML trials were not necessarily the most accurate.
- The results demonstrate trade-offs between predictive accuracy, feature selection, and computational cost.

## AutoML Platform Classification

FLAML is a **full-code AutoML framework** because users interact with it through Python to prepare data, configure experiments, execute model searches, and analyze results.

Although model selection and hyperparameter tuning are automated, the workflow still requires programming.

H2O AutoML was also accessed through its Python API in this assignment.

## Reproducibility Notes

- AutoML search budgets were set to 300 seconds.
- Random seed: 42.
- H2O experiments used `nfolds=0` and an explicit validation leaderboard frame.
- AutoML search outcomes may vary with hardware, available algorithms, and execution conditions.
- XGBoost was unavailable in the local H2O installation and was skipped.
- The held-out test dataset was kept separate from model selection.
- The `results/` directory contains exported experiment summaries and leaderboards.

## Conclusion

Both FLAML and H2O AutoML successfully identified competitive regression models for predicting athlete total lifting performance.

The full-feature FLAML LightGBM model achieved the strongest validation result, while H2O demonstrated competitive performance with both its full and reduced feature sets.

The experiments highlight the benefits of automated model optimization and the importance of evaluating feature selection, validation accuracy, and computational efficiency together.

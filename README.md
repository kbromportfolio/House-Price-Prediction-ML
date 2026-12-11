# House Price Prediction
# PM01: Project Setup

## Project objectives
- Predict residential house sale prices using property attributes.
- Build a reproducible data-cleaning, exploratory analysis, modeling, and evaluation workflow.
- Compare appropriate regression models and select one that performs well on unseen houses.
- Provide reusable Python scripts and evaluation artifacts for future runs.

The primary success measures will be mean absolute error (MAE), root mean squared error (RMSE), and R-squared (R2). The final model will be assessed with a held-out test set and reported in `reports/model_evaluation.md`.

## Dataset

The project uses the Ames Housing dataset (`data/raw/AmesHousing.csv`). It contains 2,930 rows and 82 columns, including the target column `SalePrice`. The dataset includes structural, location, condition, size, and sale-related attributes for homes in Ames, Iowa.

Before modeling, data will be checked for missing values, duplicate records, outliers, invalid categories, and train/test leakage. Do not modify the raw dataset; write cleaned or transformed versions to `data/cleaned/`.

## Project structure

- `data/raw/` - original, unmodified dataset
- `data/cleaned/` - cleaned and feature-engineered datasets
- `notebooks/` - exploration, cleaning, analysis, and model development
- `src/` - reusable preprocessing, training, and prediction code
- `models/` - saved model artifacts
- `reports/` - evaluation results and figures
- `documentation/` - project proposal and project-management documents

## Environment setup

Use Python 3.10 or newer.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Running the workflow

The notebooks provide the main analysis workflow:

1. `notebooks/01_data_exploration.ipynb`
2. `notebooks/02_data_cleaning.ipynb`
3. `notebooks/03_exploratory_analysis.ipynb`
4. `notebooks/04_model_development.ipynb`

Launch the notebooks with:

```powershell
jupyter notebook
```

# PM02: Data Collection

## Dataset inventory

- **Dataset:** Ames Housing
- **Raw file:** `data/raw/AmesHousing.csv`
- **Rows:** 2,930
- **Columns:** 82
- **Target:** `SalePrice`
- **Duplicate rows:** 0
- **Numerical columns:** 39
- **Categorical columns:** 43
- **Data dictionary:** `documentation/data_dictionary.csv`

The raw dataset is the source of record and is not be modified during analysis. All cleaning, transformations and feature engineering outputs will be belong in `data/cleaned/`.

## Data variables

The dataset contains property identifiers, zoning and neighborhood information, lot characteristics, building specifications, basement and garage attributes, condition and quality ratings, sale details, and the `SalePrice` target. 

# PM03: Data Cleaning

## Cleaning workflow

Run the reusable preprocessing script from the project root:

```powershell
python src/data_preprocessing.py
```

This creates `data/cleaned/AmesHousing_cleaned.csv` and reports duplicate removal, missing-value treatment, and IQR outlier capping in the console.

Cleaning rules:

- Preserve the raw dataset; only the cleaned copy is modified.
- Remove duplicate records.
- Represent missing values for absent property features with `None` or `0`.
- Fill remaining categorical missing values with the mode and remaining numeric missing values with the median.
- Convert code-like and categorical fields to appropriate categorical/string types.
- Cap continuous feature outliers using 1.5 * IQR bounds.
- Preserve `SalePrice` and identifier columns without outlier transformations.

# PM04: Exploratory Data Analysis

Run `notebooks/03_exploratory_analysis.ipynb` after PM03 to explore the cleaned dataset. It creates charts in `reports/figures/` for the sale-price distribution, numeric correlations, living-area/price relationship, price by quality, and neighborhood median prices.

The notebook reports descriptive statistics and highlights associations only; it does not treat correlations as causal or use the analysis to make model-selection decisions.

# PM05: Feature Engineering

Run the feature-preparation step from the project root:

```powershell
python src/feature_engineering.py
```

The script splits `data/cleaned/AmesHousing_cleaned.csv` into reproducible 80/20 train/test sets and writes the model-ready files to `data/cleaned/model_ready/`:

- `X_train.csv` and `X_test.csv` contain numeric features with numeric scaling and one-hot encoded categorical features.
- `y_train.csv` and `y_test.csv` contain the separate `SalePrice` targets.
- `preprocessor.joblib` stores the fitted training-only imputer, scaler, and encoder for consistent transformation of new records.
- `feature_metadata.json` records split settings and output dimensions.

The identifier columns `Order` and `PID` are excluded from predictors. `notebooks/04_model_development.ipynb` runs the same workflow and checks the resulting split dimensions and feature alignment.

 # PM06: Model Development

Train the Linear Regression, Decision Tree, and Random Forest candidates from the project root:

```powershell
python src/train_model.py
```

The script:

- Loads the model-ready 80/20 split with a fixed random seed.
- Fits Linear Regression, Decision Tree, and Random Forest regressors.
- Evaluates each model on the held-out test set using MAE, RMSE, and R-squared.
- Saves `linear_regression.joblib`, `decision_tree.joblib`, `random_forest.joblib`, `best_model.joblib`, `model_comparison.csv`, and `model_metrics.json` in `models/`.

The `best_model.joblib` file is selected by the lowest held-out RMSE.

# PM07: Model Evaluation

Generate the final evaluation outputs from the project root:

```powershell
python src/predict.py
```

The script loads `models/best_model.joblib`, predicts the 586 held-out test rows, and writes:

- `reports/actual_vs_predicted.csv` - actual prices, predicted prices, residuals, and absolute errors
- `reports/figures/actual_vs_predicted.png` - actual-versus-predicted scatter plot
- `reports/model_evaluation_summary.json` - selected-model metrics and residual summary

The detailed interpretation and model comparison are in `reports/model_evaluation.md`.

# PM08: Final Predictions   

Generate prediction results for unseen property records with the selected model:

```powershell
python src/predict.py --input "path/to/unseen_properties.csv"
```

By default, the script uses the held-out model-ready test features and writes:

- `reports/final_predictions.csv` - record number, identifiers when available, actual price when supplied, predicted price, residual, and absolute error
- `reports/final_predictions_summary.json` - PM08 record count and optional held-out metrics

The input may contain raw or cleaned Ames Housing records (including `SalePrice` when available), or model-ready feature columns. Raw/cleaned records are transformed using `data/cleaned/model_ready/preprocessor.joblib`; no retraining or target leakage occurs.

# PM09: Documentation

Project documentation is complete, including setup instructions, model findings, limitations, and prediction usage.

# PM10: Final Review & GitHub Publication

Review and validate the complete workflow, confirm the model results and generated reports, capture project screenshots, and publish the repository as a completed portfolio project.

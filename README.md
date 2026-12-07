# House Price Prediction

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


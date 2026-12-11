# House Price Prediction Using Machine Learning

**Portfolio Project | Data Science / Predictive Analytics | Intermediate**

## Project Information

- **Project type:** Individual portfolio project
- **Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Jupyter Notebook, SQL and GitHub
- **Estimated duration:** 3 weeks
- **Repository:** `House-Price-Prediction-ML`

## Project Aim

Develop a reproducible machine learning workflow that predicts residential house sale prices using property characteristics. The project will cover data setup, cleaning, exploratory analysis, feature preparation, model development, evaluation and documentation.

## Objectives

- Set up a structured GitHub repository and project environment.
- Select and verify a suitable residential property dataset.
- Explore price distributions and relationships among property features.
- Clean missing values, duplicates, inconsistent types and outliers without overwriting the raw data.
- Prepare numerical and categorical features and prevent training/test data leakage.
- Train and compare at least three supervised regression models.
- Evaluate models with MAE, RMSE and R-squared on unseen test data.
- Identify the strongest predictive features and document model limitations.
- Provide reusable preprocessing, training and prediction scripts.

## Selected Dataset

**Ames Housing Dataset**

- Source file: `data/raw/AmesHousing.csv`
- Records: 2,930
- Columns: 82
- Target variable: `SalePrice`
- Scope: residential property attributes in Ames, Iowa

Key attribute groups include location and neighborhood, lot and structure size, year built and remodelled, number of rooms and bathrooms, building and exterior condition, garage features, basement features and sale information.

## Methodology

| Phase | Planned Work | Output |
|---|---|---|
| PM01-02 Setup and data collection | Confirm objectives, repository structure, environment and dataset. | Project environment and raw dataset |
| PM03 Data cleaning | Handle missing values and outliers; verify types and duplicates. | Cleaned dataset |
| PM04 Exploratory analysis | Analyse distributions, correlations and location effects. | EDA notebook and figures |
| PM05 Feature preparation | Encode categories, scale or transform features if needed, and split data. | Model-ready data |
| PM06 Model development | Train Linear Regression, Decision Tree and Random Forest models. | Trained model candidates |
| PM07 Model evaluation | Compare MAE, RMSE and R-squared; inspect prediction errors. | Evaluation report |
| PM08 Final prediction | Use the selected model for unseen property records. | Prediction examples |
| PM09-10 Documentation and publication | Document results and limitations, validate code and publish. | Completed GitHub project |

## Proposed Regression Models

| Algorithm | Role |
|---|---|
| Linear Regression | Establish an interpretable baseline |
| Decision Tree Regressor | Model non-linear feature relationships |
| Random Forest Regressor | Combine decision trees to reduce variance |
| Gradient Boosting Regressor | Test a boosted ensemble for improved accuracy |

The final model will be selected using held-out test performance, reproducibility and interpretability rather than accuracy alone.

## Evaluation Metrics

- **MAE:** Average absolute difference between predicted and actual sale prices.
- **RMSE:** Prediction error metric that gives more weight to large errors.
- **R-squared:** Proportion of target variation explained by the model.

The objective is to minimise MAE and RMSE while achieving strong R-squared on the held-out test set.

## Project Outputs

- Cleaned and prepared Ames Housing data.
- Reproducible Jupyter notebooks for exploration, cleaning and modelling.
- Preprocessing, training and prediction Python modules.
- A comparison of regression model performance.
- A saved final model and representative house price predictions.
- Visualisations, an evaluation report and documented limitations.
- A complete README and publicly accessible GitHub repository.

## Three-Week Plan

| Period | Activities | Expected Output |
|---|---|---|
| Week 1 | Project setup, data collection, cleaning and initial EDA | Configured project and prepared dataset |
| Week 2 | EDA, feature preparation and model development | Compared trained models |
| Week 3 | Evaluation, predictions, documentation and publication | Completed portfolio project |

## Success Criteria

- The raw Ames dataset remains unchanged and processing is reproducible.
- Cleaning decisions and feature transformations are documented.
- At least three regression models are trained and evaluated consistently.
- Final metrics are calculated on unseen test data.
- The final model can predict a new house's sale price.
- Results, assumptions and limitations are clearly reported.

**Project status:** PM01-PM09 are complete. The Ames Housing dataset is prepared, candidate models are trained and compared, predictions are generated, and project documentation is complete. PM10 final review and GitHub publication remain.

> Predicted prices are estimates for data analysis and portfolio demonstration; they are not formal property valuations.

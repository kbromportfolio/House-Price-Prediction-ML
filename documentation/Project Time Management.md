# House Price Prediction - Project Time Management

**Project duration:** 3 weeks (15 working days)

**Project objective:** Complete a reproducible machine learning project from environment setup and Ames Housing data preparation through model evaluation, final predictions, documentation and GitHub publication.

## Three-Week Project Plan

| Phase | Activities | Deliverables | Duration |
|---|---|---|---|
| PM01 Project Setup | Define objectives; verify Ames Housing; establish repository and folders. | Project environment and dataset | 1 day |
| PM02 Data Collection | Review data fields, types, documentation and target variable. | Raw dataset and variable notes | 1 day |
| PM03 Data Cleaning | Handle missing values and duplicates; review types and outliers. | Cleaned dataset | 2 days |
| PM04 Exploratory Analysis | Analyse price distributions, correlations and property features. | EDA notebook and charts | 2 days |
| PM05 Feature Engineering | Encode categories, prepare features and split training/test data. | Model-ready dataset | 2 days |
| PM06 Model Development | Train Linear, Decision Tree, Random Forest and optional boosting models. | Trained models | 2 days |
| PM07 Model Evaluation | Compare MAE, RMSE and R-squared and inspect prediction errors. | Model comparison report | 1 day |
| PM08 Final Predictions | Generate predictions with the selected model for unseen records. | Prediction results | 1 day |
| PM09 Documentation | Document methodology, findings, assumptions and limitations. | README and reports | 1 day |
| PM10 Final Review | Run validation checks, capture results and publish the repository. | Completed portfolio project | 2 days |

## Week 1 - Data Preparation

- Days 1-2: PM01 Project Setup and PM02 Data Collection
- Days 3-4: PM03 Data Cleaning
- Day 5: Start PM04 Exploratory Data Analysis
- **Milestone 1:** Ames Housing data is documented and cleaning is reproducible.

## Week 2 - Model Development

- Days 6-7: Complete PM04 Exploratory Data Analysis
- Days 8-9: PM05 Feature Engineering
- Day 10: PM06 Model Development
- **Milestone 2:** Regression candidates are trained and ready for consistent evaluation.

## Week 3 - Evaluation and Publication

- Day 11: PM07 Model Evaluation
- Day 12: PM08 Final Predictions
- Day 13: PM09 Documentation
- Days 14-15: PM10 Final Review and GitHub Publication
- **Milestone 3:** A validated portfolio project is published.

## Progress Checklist

- [x] PM01 Project Setup
- [ ] PM02 Data Collection
- [ ] PM03 Data Cleaning
- [ ] PM04 Exploratory Data Analysis
- [ ] PM05 Feature Engineering
- [ ] PM06 Model Development
- [ ] PM07 Model Evaluation
- [ ] PM08 Final Predictions
- [ ] PM09 Documentation
- [ ] PM10 Final Review and GitHub Publication

**Overall progress:** 1 of 10 phases complete.

## Repository Structure

| Folder or File | Purpose |
|---|---|
| `data/raw/` | Original `AmesHousing.csv` |
| `data/cleaned/` | Reproducibly cleaned datasets |
| `notebooks/` | 01 exploration, 02 cleaning, 03 EDA and 04 model development |
| `src/` | Preprocessing, training and prediction scripts |
| `models/` | Saved model artifacts |
| `reports/` | Evaluation report and figures |
| `documentation/` | Project proposal and project-management documents |
| `README.md` | Project overview and setup instructions |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excluded local and temporary files |

## Quality Checklist

- Commit meaningful changes regularly.
- Keep raw data separate from cleaned data.
- Document cleaning decisions and assumptions.
- Prevent train/test leakage through fitted preprocessing pipelines.
- Use MAE, RMSE and R-squared consistently.
- Use unseen test data for final model selection and reporting.
- Record model limitations and document the project clearly.

**Recommendation:** Allow 2-4 hours per week as a minimum. The three-week schedule may be extended to six weeks if needed; project quality and reproducibility are more important than speed.

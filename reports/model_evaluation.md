# Model Evaluation

## Methodology

The model-ready 80/20 train/test split was created with `random_state=42`. The three regression candidates were trained only on the training rows and evaluated once on the held-out test rows. The primary model-selection metric is RMSE, with MAE and R-squared reported as supporting measures.

Run the training pipeline from the project root:

```powershell
python src/train_model.py
```

## Results

| Model | MAE | RMSE | R-squared |
|---|---:|---:|---:|
| Random Forest | $15,572.46 | $26,329.48 | 0.9135 |
| Decision Tree | $24,500.98 | $36,495.59 | 0.8339 |
| Linear Regression | $4,764,422,177,459.89 | $77,438,728,104,679.44 | -747,953,945,788.4485 |

The Random Forest was selected as the best model by the lowest held-out RMSE. It explains approximately 91.35% of the test-set target variance. The basic Linear Regression fit is numerically unstable on the encoded feature matrix and should not be selected despite being included as a required baseline candidate.

Model metrics are stored in `models/model_comparison.csv` and `models/model_metrics.json`. Model development artifacts are stored in `models/`. Saved candidates include `linear_regression.joblib`, `decision_tree.joblib`, `random_forest.joblib`, and `best_model.joblib`.

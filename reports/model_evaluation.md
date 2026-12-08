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

## PM07: Model Comparison and Price Analysis

### Ranking

The held-out test ranking is:

1. **Random Forest** - MAE $15,572.46, RMSE $26,329.48, R-squared 0.9135
2. **Decision Tree** - MAE $24,500.98, RMSE $36,495.59, R-squared 0.8339
3. **Linear Regression** - numerically unstable on this encoded matrix, with extreme error and negative R-squared

Random Forest has the lowest MAE and RMSE and the highest R-squared, so it provides the most reliable point estimate among the three candidates for this test split.

### Actual-versus-predicted analysis

The chart and row-level comparison are generated for the selected Random Forest model:

- [`actual_vs_predicted.csv`](actual_vs_predicted.csv)
- [`actual_vs_predicted.png`](figures/actual_vs_predicted.png)
- [`model_evaluation_summary.json`](model_evaluation_summary.json)

Run:

```powershell
python src/predict.py
```

Points closer to the dashed actual-equals-predicted line indicate better predictions. The chart should be interpreted together with the residual values: positive residuals indicate under-prediction, while negative residuals indicate over-prediction.

For the 586 held-out rows, the Random Forest's mean residual is $1,626.43, indicating a small average tendency to under-predict. The median absolute error is $10,220.92 and the largest absolute error is $245,679.36, showing that most predictions are reasonably close while a small number of extreme cases remain difficult.

### Conclusion

The Random Forest model should be retained as the project model for the current feature preparation and test split. The Decision Tree is a much weaker alternative, while the basic Linear Regression result is not considered a valid usable model because of its extreme coefficients or prediction instability.

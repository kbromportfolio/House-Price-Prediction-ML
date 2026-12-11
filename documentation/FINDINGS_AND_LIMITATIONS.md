# Findings and Limitations

## Findings

### Model comparison

The final model comparison used 2,344 training records and 586 held-out test records.

| Model | MAE | RMSE | R-squared |
|---|---:|---:|---:|
| Random Forest | $15,572.46 | $26,329.48 | 0.9135 |
| Decision Tree | $24,500.98 | $36,495.59 | 0.8339 |
| Linear Regression | $4,764,422,177,459.89 | $77,438,728,104,679.44 | -747,953,945,788.4485 |

Random Forest ranked first under the project’s primary selection metric, held-out RMSE. It explained approximately 91.35% of the variance in held-out sale prices and outperformed the Decision Tree on MAE, RMSE, and R-squared.

### Error analysis

For the 586 held-out predictions:

- Mean residual: $1,626.43
- Median absolute error: $10,220.92
- Maximum absolute error: $245,679.36

The positive mean residual indicates a small average tendency to under-predict sale prices. The median absolute error is well below the mean absolute error, showing that most predictions are close while a limited number of large errors raise the average.

The detailed actual, predicted, residual, and absolute-error values are available in [actual_vs_predicted.csv](../reports/actual_vs_predicted.csv). The corresponding chart is [actual_vs_predicted.png](../reports/figures/actual_vs_predicted.png).

### Linear Regression finding

Ordinary Linear Regression was unstable in this feature representation. Its extreme MAE, RMSE, negative R-squared, and predicted magnitude indicate that it should not be interpreted as a valid baseline result or operational model.

The 330-column, one-hot encoded and dense feature matrix, together with unregularized least squares, can contribute to poor numerical behavior and extreme predictions. A regularized formulation or a model-specific feature pipeline would be required for a reliable linear comparison.

## Limitations

### Evaluation

- Model selection is based on a single 80/20 split rather than cross-validation.
- The reported test metrics may vary with another random split or retraining process.
- No hyperparameter tuning was used for the Decision Tree or Random Forest.
- The Random Forest and residual table should be monitored for drift before use on a new period or market.

### Data scope

- The dataset represents houses in Ames, Iowa and may not generalize to other cities or countries.
- Sale prices reflect the dataset’s historical market period and cannot be assumed to match current local conditions.
- The model may encode historical neighborhood, construction, and sale patterns that should not be treated as causal factors.
- Identifier fields `Order` and `PID` were excluded because they are identifiers rather than property characteristics.

### Cleaning and preprocessing

- Missing-value imputation and IQR outlier capping can alter source observations.
- Capping configured continuous variables reduces the influence of extreme values but may suppress valid unusual properties.
- Categorical imputation and one-hot encoding depend on categories observed in the training data.
- New categories are handled with `handle_unknown="ignore"` by the fitted encoder.

### Model interpretation

- Random Forest provides point estimates rather than calibrated confidence or probability intervals.
- Its multi-feature structure makes direct coefficient-based interpretation less straightforward than for Linear Regression.
- The project does not yet include feature-importance analysis or a full sensitivity study.
- Residual plots and test-set summaries should not be interpreted as proof of individual attribution or causality.

### Intended use

The model is suitable for portfolio demonstration, workflow validation, and approximate historical-data comparison. It is not a certified property appraisal, mortgage decision system, or substitute for professional market analysis.

## Recommended next steps

1. Compare multiple stratified or repeated train/test splits or use cross-validation.
2. Tune Random Forest depth, leaf size, feature sampling, and tree count.
3. Replace the basic linear baseline with Ridge or Lasso regression.
4. Calibrate residual or prediction intervals for uncertainty reporting.
5. Test feature importance and remove weak or unstable variables.
6. Validate with properties from a later period or a separate geographic market.
7. Monitor model and data drift if the workflow is deployed.

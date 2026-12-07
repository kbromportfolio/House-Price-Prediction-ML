# Data

## Raw data

`raw/AmesHousing.csv` is the original project dataset:

- 2,930 records
- 82 columns
- Target: `SalePrice`
- No duplicate rows were detected in the initial data check

The raw data is kept unchanged. It can be loaded with:

```python
import pandas as pd

data = pd.read_csv("data/raw/AmesHousing.csv")
```

## Cleaned data

Store reproducibly processed datasets and feature-engineered outputs in `cleaned/`. Cleaning scripts should derive cleaned data rather than overwrite `raw/AmesHousing.csv`.

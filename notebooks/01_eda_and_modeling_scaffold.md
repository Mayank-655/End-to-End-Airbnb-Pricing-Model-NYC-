# Airbnb NYC – EDA & Modeling (Scaffold)

This file is a scaffold for an exploratory data analysis and modeling notebook.
You can either keep it as Markdown or recreate it as a Jupyter notebook.

## 1. Load Data

- Load `AB_NYC_2019.csv` using the helpers in `airbnb_ds.data`.
- Inspect head, shape, basic statistics, and missing values.

## 2. Exploratory Data Analysis (EDA)

- Distribution of `price` (histogram, log‑scale variant).
- Distribution of `minimum_nights`, `availability_365`, `number_of_reviews`.
- Price by:
  - `room_type`
  - `neighbourhood_group`
- Simple correlation heatmap for numeric features.

## 3. Feature Engineering

- Reuse logic from `airbnb_ds.features.build_modeling_frame`.
- Optionally add:
  - Price per minimum stay night.
  - Binned availability categories.

## 4. Modeling

- Baseline: linear regression.
- Tree‑based: random forest or gradient boosting.
- Record metrics: MAE, RMSE, R².
- Plot and interpret feature importances.

## 5. Insights & Conclusions

- What features most strongly affect price?
- Differences across neighbourhoods and room types.
- 3–5 bullet‑point recommendations a host or platform team could act on.


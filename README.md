# Airbnb NYC – Data Analysis & Price Prediction

This project is an end‑to‑end **data science and business analytics case study** on the NYC Airbnb Open Data. I explore the data, build visual dashboards, and train a **supervised learning model** to predict nightly listing price from property and location features.

It’s designed to showcase skills in **EDA, feature engineering, modeling, evaluation, and BI reporting** for data scientist and analytics roles.

---

## 1. Project Goals

- **Understand** how room type, neighbourhood, availability, and reviews relate to price.
- **Build** a reproducible pipeline to **predict nightly price** from listing features.
- **Communicate** insights through an interactive **Power BI dashboard** and written justifications.

---

## 2. Data

- **Dataset**: NYC Airbnb Open Data (`AB_NYC_2019.csv`) from Kaggle.  
- **Target**: `price` (nightly price in USD).  
- **Key features** (examples):
  - `room_type`, `neighbourhood_group`
  - `minimum_nights`, `number_of_reviews`
  - `reviews_per_month`, `availability_365`

---

## 3. Data Science: Price Prediction Model

**Problem**  
Predict nightly listing price from features such as room type, neighbourhood, minimum nights, reviews, and availability.

**Approach**

- Clean the raw CSV (deduplicate, remove non‑positive prices, clip extreme outliers).
- Engineer numeric and categorical features (one‑hot encoding for room type and neighbourhood).
- Train and evaluate:
  - **Baseline**: Linear Regression  
  - **Main model**: **Random Forest Regressor**
- Evaluate using **MAE**, **RMSE**, and **R²**.
- Make the pipeline **reproducible** via CLI script and Jupyter notebook.

### 3.1 Run the model (from project root)

```bash
# Install dependencies
pip install -r requirements.txt

# Train and evaluate (saves model to models/price_model.joblib)
python train_price_model.py --csv AB_NYC_2019.csv --model models/price_model.joblib
```

This will:

- Load and clean the dataset.
- Build the feature matrix and target.
- Train a Random Forest model.
- Print evaluation metrics.
- Save the trained model to `models/price_model.joblib`.

### 3.2 Explore in a notebook

Open `notebooks/01_eda_and_modeling.ipynb` to see the workflow step‑by‑step:

- **EDA**
  - Price and numeric feature distributions.
  - Price by **room type** and **neighbourhood group**.
  - Correlation heatmap for numeric variables.
- **Feature engineering**
  - Same logic as the CLI pipeline (numeric + one‑hot encoded categoricals).
- **Modeling**
  - Linear regression baseline and Random Forest model.
  - Metrics: **MAE**, **RMSE**, **R²**.
  - Feature importance plot and interpretation.

Run Jupyter from the project root so relative paths work:

```bash
jupyter notebook
# then open notebooks/01_eda_and_modeling.ipynb
```

---

## 4. Business Analytics: Power BI Dashboard

In addition to the modeling pipeline, the project includes a **Power BI dashboard** to communicate insights to non‑technical stakeholders.

### 4.1 Excel preparation

Use `prepare_dataset.py` to convert a CSV dataset into an Excel file with multiple sheets (all data, summaries, and statistics):

```bash
# Install required packages (if not already installed)
pip install pandas openpyxl

# Run the preparation script
python prepare_dataset.py AB_NYC_2019.csv
```

This creates `Dataset_Data.xlsx` with:

- **All_Data**: complete cleaned dataset  
- **Summary sheets**: aggregated statistics by category  
- **Statistics**: basic statistical summary  

### 4.2 Power BI dashboard

High‑level steps (see `POWER_BI_GUIDE.md` for details):

1. Open **Power BI Desktop**.
2. **Get Data → Excel** → select `Dataset_Data.xlsx`.
3. Build 4–6 **information‑dense** visuals, for example:
   - Time series trends (e.g. price or reviews over time).
   - Geographic distribution by neighbourhood group.
   - Category comparison (room types, boroughs).
   - Distribution and correlation analyses.
4. Save the dashboard as `Dashboard.pbix`.

There is also a `justification_template.md` to help write a **short report** explaining chart choices, colors, and design decisions.

---

## 5. Project Structure

```text
Airbnb_Project/
├── src/airbnb_ds/              # Data science package: load, clean, features, model
│   ├── __init__.py
│   ├── data.py                 # Load raw CSV, basic cleaning
│   ├── features.py             # Build modeling dataset (X, y)
│   └── model.py                # Train, evaluate, save/load models
│
├── notebooks/
│   └── 01_eda_and_modeling.ipynb   # EDA + modeling walkthrough
│
├── models/                     # Saved model (after running train_price_model.py)
│
├── train_price_model.py        # CLI: train → evaluate → save price model
├── prepare_dataset.py          # CSV → Excel preparation for BI
├── download_airbnb_data.py     # Airbnb-specific download/prep helper
│
├── POWER_BI_GUIDE.md           # Step-by-step Power BI instructions
├── COMPLETE_POWER_BI_GUIDE.md  # More detailed Power BI guide
├── justification_template.md   # Template for Word justification document
├── AIRBNB_VISUALIZATIONS.md    # Suggested visualizations
│
├── AB_NYC_2019.csv             # Raw Airbnb dataset (example)
├── Dataset_Data.xlsx           # Prepared Excel (generated)
├── Dashboard.pbix              # Power BI dashboard (generated)
├── Justification.docx          # Justification document (generated)
│
├── requirements.txt
└── README.md
```

---

## 6. Key Skills Demonstrated

- **Data science**
  - Data cleaning, exploratory analysis, feature engineering.
  - Supervised learning (regression) with proper evaluation metrics.
  - Model interpretation via feature importance.
- **Analytics & BI**
  - Information‑dense dashboards.
  - Clear visual communication and written justification of design choices.
- **Engineering**
  - Reproducible CLI pipeline.
  - Structured Python package under `src/`.
  - Notebook + script combination for both exploration and production‑style runs.


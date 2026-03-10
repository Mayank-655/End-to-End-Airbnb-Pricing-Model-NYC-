# Airbnb NYC – Data Analysis & Price Prediction

A **data science** and **business analytics** project on the [NYC Airbnb Open Data](https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data): exploratory analysis, dashboards, and a **supervised learning** pipeline to predict listing price from property and location features. Suitable as a portfolio piece for **data scientist** and analytics roles.

---

## Data Science: Price Prediction Model

**Problem:** Predict nightly listing price from features such as room type, neighbourhood, minimum nights, reviews, and availability.

**Approach:** Clean the raw CSV, engineer numeric and categorical features, then train and evaluate a **Random Forest** regressor (with a linear regression baseline). The pipeline is reproducible via CLI and a Jupyter notebook.

### Run the model (from project root)

```powershell
# Install dependencies
pip install -r requirements.txt

# Train and evaluate (saves model to models/price_model.joblib)
python train_price_model.py --csv AB_NYC_2019.csv --model models/price_model.joblib
```

### Explore in a notebook

Open `notebooks/01_eda_and_modeling.ipynb` for:

- **EDA**: price and numeric feature distributions, price by room type and neighbourhood, correlation heatmap  
- **Feature engineering**: same logic as the CLI pipeline  
- **Modeling**: linear regression baseline + Random Forest, metrics (MAE, RMSE, R²), feature importance  

Run all cells from the project root (e.g. start Jupyter from the repo root so `notebooks/` and `src/` are in the right place).

### Project structure (data science)

```
Airbnb_Project/
├── src/airbnb_ds/          # Package: load, clean, features, model
├── notebooks/              # 01_eda_and_modeling.ipynb
├── models/                 # Saved model (price_model.joblib) after training
├── train_price_model.py    # CLI: train → evaluate → save model
├── requirements.txt
└── README.md
```

---

## Assignment Overview (Business Analytics)

Create a comprehensive dashboard with multiple information-dense visualizations using a clean dataset from Kaggle.

## Deliverables Required
1. **Excel File**: Cleaned and structured data
2. **Power BI File**: Dashboard with multiple visualizations
3. **Word File**: Justification document (0.5-1 page)

## Choose Your Dataset

### Recommended Datasets
See `DATASET_OPTIONS.md` for a list of clean, business-focused datasets perfect for this assignment.

**Top Recommendation**: **Superstore Sales Dataset**
- Link: https://www.kaggle.com/datasets/vivek231/superstore
- Very clean, business-focused, multiple dimensions
- Perfect for creating information-dense visualizations

### Other Options
- Retail Sales Data
- E-commerce Sales Data
- HR Analytics
- Customer Shopping Behavior
- Financial/Stock Market Data

## Quick Start Guide

### Step 1: Download Your Dataset
1. Visit Kaggle and choose a dataset (see `DATASET_OPTIONS.md`)
2. Download the CSV file
3. Place it in this project folder

### Step 2: Prepare Excel File
```powershell
# Install required packages (if not already installed)
pip install pandas openpyxl

# Run the preparation script
python prepare_dataset.py your_dataset.csv
```

Or if you have only one CSV file in the folder:
```powershell
python prepare_dataset.py
```

This will create `Dataset_Data.xlsx` with:
- **All_Data**: Complete cleaned dataset
- **Summary sheets**: Aggregated statistics by category
- **Statistics**: Basic statistical summary

### Step 3: Create Power BI Dashboard
1. Open **Power BI Desktop**
2. **Get Data** → **Excel** → Select your Excel file
3. Follow `POWER_BI_GUIDE.md` for detailed instructions
4. Create 4-6 information-dense visualizations
5. Each visualization should tell a **different key message**
6. Save as `Dashboard.pbix`

### Step 4: Write Justification Document
1. Open `justification_template.md`
2. Copy content to Word
3. Fill in your justifications for each visualization
4. Include:
   - Why you chose each graphic style
   - Color selection rationale
   - Design decisions
   - Figure captions
5. Save as `Justification.docx`

## Power BI Visualization Ideas

Create multiple visualizations, each with a **different key message**:

1. **Time Series Analysis**
   - Key Message: Trends over time
   - Type: Line chart with multiple series

2. **Geographic Distribution**
   - Key Message: Regional patterns
   - Type: Map or geographic heatmap

3. **Category Comparison**
   - Key Message: Performance by category
   - Type: Stacked/grouped bar chart

4. **Distribution Analysis**
   - Key Message: Data distribution patterns
   - Type: Histogram, box plot, or density chart

5. **Correlation Analysis**
   - Key Message: Relationships between variables
   - Type: Scatter plot or bubble chart

6. **Composition Analysis**
   - Key Message: Market share or proportions
   - Type: Pie chart, treemap, or stacked area

## Tips for Information-Dense Visualizations

- ✅ Use **small multiples** for comparisons
- ✅ Include **sparklines** for trends
- ✅ Use **color gradients** meaningfully
- ✅ Add **reference lines** for context
- ✅ Include **summary statistics** in visuals
- ✅ Use **tooltips** for additional detail
- ✅ Combine multiple metrics in single charts
- ✅ Minimize **data ink** (remove unnecessary elements)
- ✅ Maximize **information** (show distributions, outliers, trends)

## Project Structure

```
Airbnb_Project/
├── src/airbnb_ds/              # Data science package (data, features, model)
├── notebooks/                  # 01_eda_and_modeling.ipynb (EDA + modeling)
├── models/                     # Saved model (after running train_price_model.py)
├── train_price_model.py        # CLI: train price prediction model
├── prepare_dataset.py          # Prepare any CSV → Excel for Power BI
├── download_airbnb_data.py     # Airbnb-specific download/prep
├── POWER_BI_GUIDE.md           # Step-by-step Power BI instructions
├── justification_template.md   # Template for Word document
├── README.md                   # This file
├── AB_NYC_2019.csv             # Raw Airbnb dataset
├── Dataset_Data.xlsx           # Prepared Excel (after prepare_dataset.py)
├── Dashboard.pbix              # Your Power BI dashboard
└── Justification.docx         # Your justification document
```

## Next Steps Checklist

- [ ] Choose a dataset from `DATASET_OPTIONS.md`
- [ ] Download the CSV file from Kaggle
- [ ] Run `prepare_dataset.py` to create Excel file
- [ ] Open Power BI Desktop
- [ ] Import Excel data
- [ ] Create 4-6 information-dense visualizations
- [ ] Each visualization tells a different key message
- [ ] Arrange dashboard layout
- [ ] Write justification document in Word
- [ ] Review all three deliverables before submission

## Need Help?

If you need assistance with:
- Choosing a dataset
- Running the preparation script
- Creating specific visualizations in Power BI
- Writing the justification document
- Troubleshooting issues

Just ask!

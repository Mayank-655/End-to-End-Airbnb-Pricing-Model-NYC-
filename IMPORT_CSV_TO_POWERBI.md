# How to Import CSV Directly to Power BI

## ✅ Yes! You can import CSV directly - it's actually easier!

---

## Step-by-Step: Import CSV File

### Step 1: Click "Get data"
1. In Power BI Desktop, click **"Get data"** button (top left, Home tab)
2. Or click the **"Get data from another source →"** link at the bottom of the canvas

### Step 2: Select "Text/CSV"
1. In the "Get Data" window, you'll see many options
2. Look for **"Text/CSV"** in the list
3. Click on **"Text/CSV"**
4. Click **"Connect"** button (bottom right)

### Step 3: Select Your CSV File
1. Navigate to: `C:\Users\msk24\Desktop\Airbnb_Project\`
2. Find your CSV file (e.g., `AB_NYC_2019.csv` or `Superstore.csv`)
3. Click on the CSV file
4. Click **"Open"**

### Step 4: Preview and Load
1. You'll see a preview of your data
2. Check if the data looks correct:
   - Column names are in the first row
   - Data types look correct
   - Delimiter is correct (usually comma)
3. Click **"Load"** button (bottom right)
4. Wait for data to load

### Step 5: Done!
✅ Your CSV data is now loaded into Power BI!
- You'll see your columns in the **Fields** panel (right side)
- You can now start creating visualizations

---

## Alternative: If You Don't See "Text/CSV"

### Option 1: Use "File" Category
1. Click **"Get data"**
2. Look for **"File"** category (might be collapsed)
3. Expand it and select **"Text/CSV"**

### Option 2: Search for CSV
1. Click **"Get data"**
2. Use the search box at the top
3. Type: **"CSV"**
4. Select **"Text/CSV"** from results

---

## Visual Guide

```
Power BI Desktop:
┌─────────────────────────────────────┐
│ [Get data ▼]  ← Click here         │
└─────────────────────────────────────┘
         ↓
┌─────────────────────────────────────┐
│ Get Data Window:                     │
│                                      │
│ [Search box: "CSV"]                  │
│                                      │
│ Categories:                          │
│  • File                              │
│    - Excel workbook                  │
│    - Text/CSV  ← SELECT THIS        │
│    - PDF                             │
│  • Database                          │
│  • ...                               │
│                                      │
│ [Connect] [Cancel]                   │
└─────────────────────────────────────┘
```

---

## Advantages of Using CSV Directly

✅ **No Excel driver needed** - avoids the error you saw
✅ **Faster** - direct import
✅ **Simpler** - one less step
✅ **Works immediately** - no additional software required

---

## After Importing CSV

Once your CSV is loaded:
1. Check the **Fields** panel (right side) - you should see all your columns
2. You can now create visualizations following `COMPLETE_POWER_BI_GUIDE.md`
3. Skip the Excel preparation step - you don't need it!

---

## Quick Checklist

- [ ] Click "Get data"
- [ ] Select "Text/CSV"
- [ ] Navigate to your CSV file
- [ ] Click "Open"
- [ ] Preview looks good
- [ ] Click "Load"
- [ ] ✅ Data loaded! Start creating visualizations

---

**Note**: You can skip the `prepare_dataset.py` step if you import CSV directly. However, if your CSV needs cleaning (missing values, wrong data types), you might still want to clean it first, or you can clean it in Power BI using "Transform Data".





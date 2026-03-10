# Fix Column Names in Power BI

## Problem: Columns showing as "Column1", "Column2" instead of actual names

This happens when CSV headers aren't recognized. Here's how to fix it:

---

## Solution: Transform Data to Fix Headers

### Step 1: Open Transform Data
1. In Power BI, click **"Transform data"** button (Home tab, top left)
2. Or click **"Data view"** icon (left sidebar, second icon)
3. Then click **"Transform data"** button

### Step 2: Check First Row
1. You'll see Power Query Editor open
2. Look at the first row - it should have your column names
3. If the first row has "neighbourhood_group", "price", etc., we need to promote it

### Step 3: Use First Row as Headers
1. In Power Query Editor, look at the ribbon
2. Click **"Transform"** tab
3. Click **"Use First Row as Headers"** button
4. This will make the first row become column names

### Step 4: Close and Apply
1. Click **"Close & Apply"** button (top left)
2. Wait for it to process
3. Go back to **Report view** (first icon on left sidebar)

### Step 5: Check Data Pane
1. In the **Data** pane (right side), expand **AB_NYC_2019**
2. You should now see proper column names like:
   - neighbourhood_group
   - neighbourhood
   - room_type
   - price
   - number_of_reviews
   - availability_365
   - etc.

---

## Alternative: If Headers Are Missing

If your CSV doesn't have headers:

1. In **Transform data** → Power Query Editor
2. Click on the first column header
3. Right-click → **Rename**
4. Type: "neighbourhood_group"
5. Repeat for other columns
6. Click **"Close & Apply"**

---

## Quick Check: What Columns Should You See?

For Airbnb NYC dataset, you should see:
- id
- name
- host_id
- host_name
- neighbourhood_group
- neighbourhood
- latitude
- longitude
- room_type
- price
- minimum_nights
- number_of_reviews
- last_review
- reviews_per_month
- calculated_host_listings_count
- availability_365

---

## After Fixing: Create Visualization

Once column names are fixed:
1. Drag **neighbourhood_group** to **Axis** well
2. Drag **price** to **Values** well
3. Your chart will work!





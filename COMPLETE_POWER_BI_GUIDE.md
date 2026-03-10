# Complete Power BI Dashboard Creation Guide
## Step-by-Step Instructions (No Tab Switching Needed!)

---

## PART 1: DATA PREPARATION (Do This First)

### Step 1.1: Choose and Download Dataset
1. Go to: https://www.kaggle.com/datasets/vivek231/superstore
2. Click "Download" button (create free account if needed)
3. Extract the ZIP file
4. Find the CSV file (usually named `Superstore.csv` or similar)
5. Copy it to: `C:\Users\msk24\Desktop\Airbnb_Project\`

### Step 1.2: Prepare Excel File
1. Open PowerShell in the project folder
2. Run these commands:
   ```powershell
   pip install pandas openpyxl
   python prepare_dataset.py Superstore.csv
   ```
   (Replace `Superstore.csv` with your actual filename)
3. Wait for the script to finish
4. You should see: `Dataset_Data.xlsx` created in the folder
5. ✅ **Excel file ready!** (First deliverable done)

---

## PART 2: POWER BI SETUP (Open Power BI Desktop Once)

### Step 2.1: Open Power BI and Import Data
1. Open **Power BI Desktop** (if not installed, download from Microsoft)
2. You'll see a welcome screen - click **"Get data"** or **"Get started"**
3. In the dialog box, select **"Excel"** from the list
4. Click **"Connect"**
5. Navigate to: `C:\Users\msk24\Desktop\Airbnb_Project\Dataset_Data.xlsx`
6. Select the file and click **"Open"**
7. In the Navigator window:
   - Check the box for **"All_Data"** sheet
   - Click **"Load"** (bottom right)
8. Wait for data to load (you'll see "Loading..." at bottom)
9. ✅ **Data imported!**

---

## PART 3: CREATE VISUALIZATIONS (Do All in One Session)

### Step 3.1: Switch to Report View
1. On the left sidebar, click the **second icon** (looks like a chart) - this is "Report View"
2. You should see a blank canvas

### Step 3.2: Check Your Data Fields
1. On the right side, you'll see **"Fields"** panel
2. Expand the table to see all columns
3. ✅ Make sure you can see your data columns

---

## VISUALIZATION 1: Sales Trend Over Time
**Key Message**: Sales performance trends over time, showing seasonal patterns

### Steps:
1. **Click on the canvas** (blank area) to deselect any visuals
2. In the **Visualizations** panel (right side), click the **Line Chart** icon (line going up)
3. From **Fields** panel, drag **Order Date** (or your date column) to **"Axis"** well
4. Drag **Sales** (or your sales/metric column) to **"Values"** well
5. Drag **Region** (or category column) to **"Legend"** well
6. **Format the chart:**
   - Click the **paint roller icon** (Format visual)
   - Under **Visual**, expand **Title**
   - Change title to: "Sales Trend by Region Over Time"
   - Under **X-axis**, turn off **Title** (to save space)
   - Under **Y-axis**, turn off **Title**
   - Under **Data colors**, you can change line colors
   - Under **Gridlines**, turn off **X-axis** and **Y-axis** gridlines
7. **Resize**: Click and drag corners to make it larger (about 1/3 of page width, full height)
8. ✅ **Visualization 1 Complete!**

---

## VISUALIZATION 2: Geographic Sales Distribution
**Key Message**: Sales performance by geographic region/state

### Steps:
1. **Click on empty canvas area** to deselect
2. In **Visualizations**, click **Map** icon (or **Filled Map** if available)
3. From **Fields**, drag **State** (or geographic column) to **"Location"** well
4. Drag **Sales** to **"Size"** or **"Color saturation"** well
5. **Format:**
   - Click **paint roller icon**
   - Title: "Sales Distribution by State"
   - Under **Data colors**, choose a gradient (Blue to Red)
   - Turn off unnecessary elements
6. **Resize**: Make it about 1/3 page width, full height
7. ✅ **Visualization 2 Complete!**

---

## VISUALIZATION 3: Category Performance Comparison
**Key Message**: Performance comparison across product categories

### Steps:
1. **Click empty canvas**
2. In **Visualizations**, click **Stacked Bar Chart** icon
3. Drag **Category** (or product category column) to **"Axis"** well
4. Drag **Sales** to **"Values"** well
5. Drag **Region** (or another category) to **"Legend"** well
6. **Format:**
   - Title: "Sales by Category and Region"
   - Under **Data labels**, turn **ON** "Show all"
   - Under **Gridlines**, turn off all
   - Choose distinct colors for each region
7. **Resize**: About 1/3 page width, full height
8. ✅ **Visualization 3 Complete!**

---

## VISUALIZATION 4: Profit vs Sales Analysis
**Key Message**: Relationship between sales and profitability

### Steps:
1. **Click empty canvas**
2. In **Visualizations**, click **Scatter Chart** icon
3. Drag **Sales** to **"X-axis"** well
4. Drag **Profit** to **"Y-axis"** well
5. Drag **Category** to **"Legend"** well
6. Drag **Quantity** (or another metric) to **"Size"** well (optional)
7. **Format:**
   - Title: "Profit vs Sales Analysis by Category"
   - Under **Gridlines**, turn off all
   - Under **Data colors**, choose distinct colors
8. **Resize**: About 1/3 page width, full height
9. ✅ **Visualization 4 Complete!**

---

## VISUALIZATION 5: Market Share Pie Chart
**Key Message**: Market composition by category or segment

### Steps:
1. **Click empty canvas**
2. In **Visualizations**, click **Pie Chart** icon
3. Drag **Category** to **"Legend"** well
4. Drag **Sales** to **"Values"** well
5. **Format:**
   - Title: "Market Share by Category"
   - Under **Data labels**, turn **ON** and select "Detail labels"
   - Choose distinct colors
6. **Resize**: Make it smaller, about 1/4 page width
7. ✅ **Visualization 5 Complete!**

---

## VISUALIZATION 6: Time Series Heatmap (Information-Dense)
**Key Message**: Seasonal patterns and trends across multiple dimensions

### Steps:
1. **Click empty canvas**
2. In **Visualizations**, click **Matrix** icon (table with grid)
3. Create a calculated column for Month:
   - In **Fields** panel, right-click your table name
   - Select **"New column"**
   - In formula bar, type: `Month = FORMAT([Order Date], "MMM")`
   - Press Enter
4. Drag **Month** to **"Columns"** well
5. Drag **Region** to **"Rows"** well
6. Drag **Sales** to **"Values"** well
7. **Format:**
   - Click **paint roller icon**
   - Title: "Sales Heatmap by Month and Region"
   - Under **Conditional formatting**, click **Background color**
   - Select **"Sales"** field
   - Choose color scale (e.g., Green to Red)
   - Click OK
8. **Resize**: Full width, about 1/3 page height
9. ✅ **Visualization 6 Complete!**

---

## PART 4: DASHBOARD LAYOUT (Arrange Everything)

### Step 4.1: Arrange Visualizations
1. **Top Row**: Place Visualizations 1, 2, and 3 side by side
2. **Middle Row**: Place Visualization 6 (heatmap) full width
3. **Bottom Row**: Place Visualizations 4 and 5 side by side
4. **Align and resize** so everything looks professional:
   - Select multiple visuals: Hold **Ctrl** and click each
   - Use **Format** → **Align** to align them
   - Make sure spacing is consistent

### Step 4.2: Add Filters (Slicers)
1. **Click empty canvas**
2. In **Visualizations**, click **Slicer** icon (looks like a filter)
3. Drag **Region** to **"Field"** well
4. **Format:**
   - Title: "Select Region"
   - Choose "Dropdown" or "List" style
5. Place it at the top of the page
6. Repeat for **Category** slicer
7. ✅ **Filters added!**

### Step 4.3: Final Formatting
1. **Page Background:**
   - Click empty canvas
   - In **Format** panel, expand **Page background**
   - Choose light color (white or light gray)
2. **Remove grid:**
   - In **View** menu, uncheck **"Show gridlines"**
3. **Check all visualizations:**
   - Make sure titles are clear
   - Remove unnecessary gridlines
   - Ensure colors are consistent
   - Check that data labels are readable

---

## PART 5: SAVE AND EXPORT

### Step 5.1: Save Dashboard
1. Click **File** → **Save As**
2. Navigate to: `C:\Users\msk24\Desktop\Airbnb_Project\`
3. Name it: `Dashboard.pbix`
4. Click **Save**
5. ✅ **Power BI file saved!** (Second deliverable done)

### Step 5.2: Verify Everything Works
1. **Test filters:** Click on slicers to make sure they filter all visuals
2. **Check tooltips:** Hover over data points to see if tooltips appear
3. **Review layout:** Make sure everything is readable and professional
4. **Check all 6 visualizations:** Each should tell a different story

---

## QUICK REFERENCE: Visualization Types and Their Uses

| Visualization | Best For | Key Message Type |
|--------------|----------|------------------|
| **Line Chart** | Trends over time | Temporal patterns |
| **Map** | Geographic data | Spatial distribution |
| **Bar Chart** | Comparisons | Category performance |
| **Scatter Plot** | Relationships | Correlation analysis |
| **Pie Chart** | Proportions | Market share |
| **Matrix/Heatmap** | Multi-dimensional | Information-dense patterns |

---

## TROUBLESHOOTING

**Problem**: Map not showing data
- **Solution**: Make sure you have State/Region column, not just coordinates

**Problem**: Date not grouping correctly
- **Solution**: Right-click date column → "New quick measure" or change data type to Date

**Problem**: Visualizations too cluttered
- **Solution**: Use filters/slicers, remove unnecessary elements, increase size

**Problem**: Colors not consistent
- **Solution**: Manually set colors in Format panel for each visualization

**Problem**: Can't see all fields
- **Solution**: Expand the table in Fields panel, or use search box

---

## CHECKLIST BEFORE SUBMITTING

- [ ] All 6 visualizations created
- [ ] Each visualization has a clear title
- [ ] Each tells a different key message
- [ ] Dashboard is well-organized and readable
- [ ] Filters/slicers work correctly
- [ ] File saved as `.pbix`
- [ ] No unnecessary gridlines or clutter
- [ ] Colors are consistent and meaningful
- [ ] All visualizations are information-dense (show multiple insights)

---

## NEXT: Justification Document

After completing the dashboard, write your justification document using the template. Each visualization should have:
- Key message it communicates
- Why you chose that chart type
- Color selection rationale
- Design decisions
- Figure caption

---

**You're done with Power BI!** 🎉

Now move to the Word document for justification.





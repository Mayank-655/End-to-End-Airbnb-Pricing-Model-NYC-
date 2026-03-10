# EXACT STEPS: All 6 Visualizations for Airbnb Dashboard

## Follow each visualization step-by-step. Complete one before moving to the next.

---

## VISUALIZATION 1: Average Price by Borough ✅

**Key Message**: Price differences across NYC boroughs

### Steps:
1. Click blank canvas
2. Click **Bar Chart** icon in Visualizations
3. Drag **neighbourhood_group** to **X-axis**
4. Drag **price** to **Values**
5. Change **"Sum of price"** to **"Average"** (click dropdown)
6. Format:
   - Paint roller icon → Y-axis → Display units: **None**
   - Y-axis → Value format: **Currency**
   - Gridlines: Turn OFF both
   - Title: **"Average Price by Borough"**
7. Resize to 1/3 page width

---

## VISUALIZATION 2: Price Distribution Map

**Key Message**: Geographic distribution of prices

### Steps:
1. Click **empty canvas area**
2. Click **Map** icon in Visualizations (globe icon)
3. Drag **latitude** to **"Latitude"** well
4. Drag **longitude** to **"Longitude"** well
5. Drag **price** to **"Size"** well (or "Color saturation")
6. Format:
   - Paint roller → Title: **"Price Distribution Map"**
   - Data colors → Choose gradient (Blue to Red)
7. Resize to 1/3 page width

---

## VISUALIZATION 3: Listings by Room Type

**Key Message**: Market composition by room type

### Steps:
1. Click **empty canvas**
2. Click **Stacked Bar Chart** icon
3. Drag **room_type** to **"Axis"** well
4. Drag **id** to **"Values"** well
5. Change **"Sum of id"** to **"Count"** (click dropdown)
6. Format:
   - Title: **"Listings by Room Type"**
   - Data labels: Turn ON
   - Gridlines: Turn OFF
   - Choose distinct colors
7. Resize to 1/3 page width

---

## VISUALIZATION 4: Price vs Reviews Scatter Plot

**Key Message**: Relationship between price and review activity

### Steps:
1. Click **empty canvas**
2. Click **Scatter Chart** icon (dots)
3. Drag **price** to **"X-axis"** well
4. Drag **number_of_reviews** to **"Y-axis"** well
5. Drag **room_type** to **"Legend"** well
6. Format:
   - Title: **"Price vs Reviews by Room Type"**
   - Gridlines: Turn OFF
   - Choose distinct colors for room types
7. Resize to 1/3 page width

---

## VISUALIZATION 5: Availability Heatmap

**Key Message**: Availability patterns by borough and room type

### Steps:
1. Click **empty canvas**
2. Click **Matrix** icon (table/grid)
3. Drag **neighbourhood_group** to **"Rows"** well
4. Drag **room_type** to **"Columns"** well
5. Drag **availability_365** to **"Values"** well
6. Change to **"Average"** (click dropdown)
7. Format:
   - Paint roller → Title: **"Average Availability by Borough and Room Type"**
   - Conditional formatting → Background color
   - Select **"availability_365"**
   - Choose color scale (Green = high, Red = low)
   - Click OK
8. Resize to full width, 1/3 page height

---

## VISUALIZATION 6: Review Distribution

**Key Message**: Review activity distribution

### Steps:
1. Click **empty canvas**
2. Click **Bar Chart** icon
3. Drag **number_of_reviews** to **"Axis"** well
4. Drag **id** to **"Values"** well
5. Change to **"Count"** (click dropdown)
6. Drag **neighbourhood_group** to **"Legend"** well
7. Format:
   - Title: **"Review Distribution by Borough"**
   - Gridlines: Turn OFF
   - Choose distinct colors
8. Resize to 1/3 page width

---

## DASHBOARD ARRANGEMENT:

### Layout:
```
┌─────────────────────────────────────────┐
│  [Viz 1]  [Viz 2]  [Viz 3]             │
│  (Price)  (Map)    (Room Type)          │
├─────────────────────────────────────────┤
│  [Viz 5: Heatmap - Full Width]         │
├─────────────────────────────────────────┤
│  [Viz 4]           [Viz 6]              │
│  (Scatter)         (Reviews)           │
└─────────────────────────────────────────┘
```

### Steps to Arrange:
1. Drag each visualization to position
2. Resize by dragging corners
3. Align them using **Format** → **Align** (select multiple with Ctrl+Click)

---

## ADD FILTERS (Slicers):

### Slicer 1: Borough
1. Click **empty canvas**
2. Click **Slicer** icon
3. Drag **neighbourhood_group** to slicer
4. Format → Title: **"Select Borough"**
5. Place at top of page

### Slicer 2: Room Type
1. Click **empty canvas**
2. Click **Slicer** icon
3. Drag **room_type** to slicer
4. Format → Title: **"Select Room Type"**
5. Place next to first slicer

---

## FINAL FORMATTING:

1. **Page Background**: Format → Page background → Light color
2. **Remove Grid**: View → Uncheck "Show gridlines"
3. **Check All Visuals**: Make sure titles are clear, no unnecessary elements

---

## SAVE:

1. **File** → **Save As**
2. Name: **"Airbnb_Dashboard.pbix"**
3. Location: `C:\Users\msk24\Desktop\Airbnb_Project\`
4. Click **Save**

---

## ✅ CHECKLIST:

- [ ] All 6 visualizations created
- [ ] Each has a clear title
- [ ] Y-axes show correct formats (currency, numbers)
- [ ] No unnecessary gridlines
- [ ] Dashboard is arranged nicely
- [ ] Filters/slicers added
- [ ] File saved as .pbix

---

**Complete one visualization at a time. When you finish Visualization 1, tell me and I'll help with the next one!**





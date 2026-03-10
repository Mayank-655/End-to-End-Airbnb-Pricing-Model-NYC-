# Airbnb NYC - Step-by-Step Visualizations

## Your Data: AB_NYC_2019
Available columns: neighbourhood_group, neighbourhood, room_type, price, number_of_reviews, availability_365, etc.

---

## VISUALIZATION 1: Price Distribution by Neighborhood
**Key Message**: Price patterns across NYC neighborhoods

### Steps:
1. **Click on the canvas** (blank white area)
2. In **Visualizations** panel (right side), click **Bar Chart** icon (vertical bars)
3. From **Data** panel, expand **AB_NYC_2019**
4. Drag **neighbourhood_group** to **"Axis"** well (at bottom of visual)
5. Drag **price** to **"Values"** well
6. **Format:**
   - Click the **paint roller icon** (Format visual) - appears when chart is selected
   - Under **Visual**, expand **Title**
   - Change title to: "Average Price by Borough"
   - Under **Data colors**, choose a color (e.g., blue)
   - Under **Gridlines**, turn off **X-axis** and **Y-axis**
7. **Resize**: Drag corners to make it larger
8. ✅ **Done!**

---

## VISUALIZATION 2: Geographic Price Map
**Key Message**: Geographic distribution of prices across NYC

### Steps:
1. **Click empty canvas area** (to deselect previous chart)
2. In **Visualizations**, click **Map** icon (globe/map)
3. Drag **latitude** to **"Latitude"** well
4. Drag **longitude** to **"Longitude"** well
5. Drag **price** to **"Size"** or **"Color saturation"** well
6. **Format:**
   - Click **paint roller icon**
   - Title: "Price Distribution Map"
   - Under **Data colors**, choose gradient (Blue to Red)
7. **Resize**: Make it about 1/3 page width
8. ✅ **Done!**

---

## VISUALIZATION 3: Room Type Comparison
**Key Message**: Market share and pricing by room type

### Steps:
1. **Click empty canvas**
2. In **Visualizations**, click **Stacked Bar Chart** icon
3. Drag **room_type** to **"Axis"** well
4. Drag **id** (or count) to **"Values"** well - this shows count
5. **Format:**
   - Title: "Listings by Room Type"
   - Under **Data labels**, turn **ON**
   - Choose distinct colors
6. **Resize**: About 1/3 page width
7. ✅ **Done!**

---

## VISUALIZATION 4: Price vs Reviews Scatter Plot
**Key Message**: Relationship between price and review activity

### Steps:
1. **Click empty canvas**
2. In **Visualizations**, click **Scatter Chart** icon (dots)
3. Drag **price** to **"X-axis"** well
4. Drag **number_of_reviews** to **"Y-axis"** well
5. Drag **room_type** to **"Legend"** well
6. **Format:**
   - Title: "Price vs Reviews by Room Type"
   - Under **Gridlines**, turn off
   - Choose distinct colors
7. **Resize**: About 1/3 page width
8. ✅ **Done!**

---

## VISUALIZATION 5: Availability Heatmap
**Key Message**: Availability patterns by neighborhood and room type

### Steps:
1. **Click empty canvas**
2. In **Visualizations**, click **Matrix** icon (table/grid)
3. Drag **neighbourhood_group** to **"Rows"** well
4. Drag **room_type** to **"Columns"** well
5. Drag **availability_365** to **"Values"** well
6. **Format:**
   - Click **paint roller icon**
   - Title: "Availability by Borough and Room Type"
   - Under **Conditional formatting**, click **Background color**
   - Select **"availability_365"**
   - Choose color scale (Green to Red)
   - Click OK
7. **Resize**: Full width, about 1/3 page height
8. ✅ **Done!**

---

## VISUALIZATION 6: Reviews Distribution
**Key Message**: Review activity distribution across listings

### Steps:
1. **Click empty canvas**
2. In **Visualizations**, click **Histogram** or **Bar Chart**
3. Drag **number_of_reviews** to **"Axis"** well
4. Drag **id** to **"Values"** well (for count)
5. Drag **neighbourhood_group** to **"Legend"** well
6. **Format:**
   - Title: "Review Distribution by Borough"
   - Turn off gridlines
   - Choose distinct colors
7. **Resize**: About 1/3 page width
8. ✅ **Done!**

---

## Arrange Dashboard:
1. **Top Row**: Place Visualizations 1, 2, 3 side by side
2. **Middle**: Place Visualization 5 (heatmap) full width
3. **Bottom Row**: Place Visualizations 4 and 6 side by side

---

## Add Filters (Slicers):
1. **Click empty canvas**
2. Click **Slicer** icon in Visualizations
3. Drag **neighbourhood_group** to slicer
4. Place at top of page
5. Repeat for **room_type**

---

## Save:
1. **File** → **Save As**
2. Name: `Airbnb_Dashboard.pbix`
3. Save in: `C:\Users\msk24\Desktop\Airbnb_Project\`

✅ **All done!**





# Power BI Template Code - Copy & Paste Ready

## These are ready-to-use formulas you can copy and paste into Power BI

---

## PART 1: POWER QUERY (M) CODE

### If you need to fix your data transformation, use this:

1. In Power BI, go to **Transform data**
2. In Power Query Editor, click **Advanced Editor** (Home tab)
3. Replace the code with this (adjust file path):

```m
let
    Source = Csv.Document(File.Contents("C:\Users\msk24\Desktop\Airbnb_Project\AB_NYC_2019.csv"),[Delimiter=",", Columns=16, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{
        {"id", Int64.Type}, 
        {"name", type text}, 
        {"host_id", Int64.Type}, 
        {"host_name", type text}, 
        {"neighbourhood_group", type text}, 
        {"neighbourhood", type text}, 
        {"latitude", type number}, 
        {"longitude", type number}, 
        {"room_type", type text}, 
        {"price", type number}, 
        {"minimum_nights", Int64.Type}, 
        {"number_of_reviews", Int64.Type}, 
        {"last_review", type date}, 
        {"reviews_per_month", type number}, 
        {"calculated_host_listings_count", Int64.Type}, 
        {"availability_365", Int64.Type}
    }),
    #"Removed Errors" = Table.RemoveRowsWithErrors(#"Changed Type", {"price"}),
    #"Filtered Rows" = Table.SelectRows(#"Removed Errors", each [price] > 0)
in
    #"Filtered Rows"
```

---

## PART 2: DAX MEASURES (Copy These)

### Create these measures in Power BI:

1. In Power BI, go to **Data view** (second icon on left)
2. Right-click on **AB_NYC_2019** table
3. Select **"New measure"**
4. Copy and paste each measure below:

### Measure 1: Average Price
```dax
Average Price = AVERAGE(AB_NYC_2019[price])
```

### Measure 2: Total Listings
```dax
Total Listings = COUNT(AB_NYC_2019[id])
```

### Measure 3: Average Reviews
```dax
Average Reviews = AVERAGE(AB_NYC_2019[number_of_reviews])
```

### Measure 4: Average Availability
```dax
Average Availability = AVERAGE(AB_NYC_2019[availability_365])
```

### Measure 5: Price by Borough (for chart)
```dax
Avg Price by Borough = 
CALCULATE(
    AVERAGE(AB_NYC_2019[price]),
    ALLSELECTED(AB_NYC_2019[neighbourhood_group])
)
```

---

## PART 3: QUICK VISUALIZATION SETUP

### Visualization 1: Average Price by Borough

**Fields to use:**
- X-axis: `neighbourhood_group`
- Y-axis: `price` (change aggregation to **Average**)
- OR use measure: `Average Price` (drag to Values)

**Format settings:**
- Y-axis → Display units: None
- Y-axis → Value format: Currency
- Title: "Average Price by Borough"

---

### Visualization 2: Listings by Room Type

**Fields to use:**
- Axis: `room_type`
- Values: `id` (change to **Count**)
- OR use measure: `Total Listings`

**Format settings:**
- Title: "Listings by Room Type"
- Data labels: ON

---

### Visualization 3: Price vs Reviews Scatter

**Fields to use:**
- X-axis: `price`
- Y-axis: `number_of_reviews`
- Legend: `room_type`

**Format settings:**
- Title: "Price vs Reviews by Room Type"
- Gridlines: OFF

---

### Visualization 4: Availability Heatmap

**Fields to use:**
- Rows: `neighbourhood_group`
- Columns: `room_type`
- Values: `availability_365` (change to **Average**)

**Format settings:**
- Conditional formatting → Background color
- Color scale: Green (high) to Red (low)
- Title: "Average Availability by Borough and Room Type"

---

### Visualization 5: Review Distribution

**Fields to use:**
- Axis: `number_of_reviews`
- Values: `id` (change to **Count**)
- Legend: `neighbourhood_group`

**Format settings:**
- Title: "Review Distribution by Borough"
- Gridlines: OFF

---

### Visualization 6: Market Share Pie Chart

**Fields to use:**
- Legend: `room_type`
- Values: `id` (change to **Count**)

**Format settings:**
- Title: "Market Share by Room Type"
- Data labels: ON (Detail labels)

---

## PART 4: COPY-PASTE FIELD CONFIGURATIONS

### For each visualization, here's exactly what to drag where:

**Chart 1 - Bar Chart:**
```
X-axis: neighbourhood_group
Values: price → Change to Average
```

**Chart 2 - Stacked Bar:**
```
Axis: room_type
Values: id → Change to Count
```

**Chart 3 - Scatter:**
```
X-axis: price
Y-axis: number_of_reviews
Legend: room_type
```

**Chart 4 - Matrix/Heatmap:**
```
Rows: neighbourhood_group
Columns: room_type
Values: availability_365 → Change to Average
```

**Chart 5 - Bar Chart:**
```
Axis: number_of_reviews
Values: id → Change to Count
Legend: neighbourhood_group
```

**Chart 6 - Pie Chart:**
```
Legend: room_type
Values: id → Change to Count
```

---

## QUICK SETUP CHECKLIST

- [ ] Data loaded correctly (16 columns visible)
- [ ] Measures created (optional but helpful)
- [ ] Chart 1: neighbourhood_group + price (Average)
- [ ] Chart 2: room_type + id (Count)
- [ ] Chart 3: price vs number_of_reviews scatter
- [ ] Chart 4: Heatmap with conditional formatting
- [ ] Chart 5: number_of_reviews distribution
- [ ] Chart 6: room_type pie chart
- [ ] All titles formatted
- [ ] Y-axes formatted to Currency where needed
- [ ] Gridlines removed
- [ ] Dashboard arranged
- [ ] File saved

---

**Use this as a reference guide while building your dashboard!**





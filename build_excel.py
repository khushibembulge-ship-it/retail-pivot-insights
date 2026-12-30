import pandas as pd
from openpyxl import load_workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Font, PatternFill, Alignment

# 1. Load the generated dataset
df = pd.read_csv("retail_sales.csv")

# 2. Build the 3 Pivot Summary tables
pivot_region = (
    df.groupby("Region", as_index=False)[["Net_Sales_INR", "Total_Cost_INR", "Profit_INR"]]
    .sum()
    .sort_values("Profit_INR", ascending=False)
)

pivot_category = (
    df.groupby("Category", as_index=False)[["Quantity", "Net_Sales_INR", "Profit_INR"]]
    .sum()
    .sort_values("Profit_INR", ascending=False)
)

month_order = ["July", "August", "September", "October", "November", "December"]
pivot_month = (
    df.groupby("Month", as_index=False)[["Net_Sales_INR", "Profit_INR"]]
    .sum()
)
pivot_month["Month"] = pd.Categorical(pivot_month["Month"], categories=month_order, ordered=True)
pivot_month = pivot_month.sort_values("Month")

# 3. Top 5 and Bottom 5 Stores & Products by Profit
store_profit = df.groupby("Store", as_index=False)[["Net_Sales_INR", "Profit_INR"]].sum()
top5_stores = store_profit.sort_values("Profit_INR", ascending=False).head(5)
bottom5_stores = store_profit.sort_values("Profit_INR", ascending=True).head(5)

prod_profit = df.groupby("Product", as_index=False)[["Quantity", "Net_Sales_INR", "Profit_INR"]].sum()
top5_products = prod_profit.sort_values("Profit_INR", ascending=False).head(5)
bottom5_products = prod_profit.sort_values("Profit_INR", ascending=True).head(5)

# 4. Dynamic 5 Written Insights from the actual data
best_region = pivot_region.iloc[0]["Region"]
best_region_profit = pivot_region.iloc[0]["Profit_INR"]
worst_region = pivot_region.iloc[-1]["Region"]
best_store = top5_stores.iloc[0]["Store"]
worst_store = bottom5_stores.iloc[0]["Store"]
best_product = top5_products.iloc[0]["Product"]
worst_product = bottom5_products.iloc[0]["Product"]
best_cat = pivot_category.iloc[0]["Category"]
best_month = pivot_month.sort_values("Profit_INR", ascending=False).iloc[0]["Month"]

insights_df = pd.DataFrame([
    ["1. Regional Profit Leader", f"{best_region} drives the highest profit at INR {best_region_profit:,.0f}, outperforming {worst_region} which needs stronger demand or tighter discounting."],
    ["2. Top Performing Store", f"{best_store} is the #1 profit-generating store, while {worst_store} sits at the bottom and should be audited for discount leakage and slow-moving stock."],
    ["3. Hero Category", f"{best_cat} is the strongest profit category overall. Focusing promotional spend here will yield the best return."],
    ["4. Product Winners vs Losers", f"{best_product} delivers the highest total profit, whereas {worst_product} contributes the least—consider repricing or bundling {worst_product}."],
    ["5. Peak Month Trend", f"{best_month} recorded the peak monthly profit. Stock up high-margin products ahead of this peak window."]
], columns=["Insight Title", "Business Finding & Recommendation"])

# 5. Write everything to Excel
excel_file = "retail_profit_insights.xlsx"
with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Raw_Data", index=False)
    pivot_region.to_excel(writer, sheet_name="Pivot_Region", index=False)
    pivot_category.to_excel(writer, sheet_name="Pivot_Category", index=False)
    pivot_month.to_excel(writer, sheet_name="Pivot_Month", index=False)

    top5_stores.to_excel(writer, sheet_name="Top_5_Bottom_5", startrow=1, index=False)
    bottom5_stores.to_excel(writer, sheet_name="Top_5_Bottom_5", startrow=9, index=False)
    top5_products.to_excel(writer, sheet_name="Top_5_Bottom_5", startrow=17, index=False)
    bottom5_products.to_excel(writer, sheet_name="Top_5_Bottom_5", startrow=25, index=False)

    insights_df.to_excel(writer, sheet_name="Written_Insights", index=False)

# 6. Add labels and 3 Pivot Charts using openpyxl
wb = load_workbook(excel_file)

ws_tb = wb["Top_5_Bottom_5"]
labels = [(1, "Top 5 Stores by Profit"), (9, "Bottom 5 Stores by Profit"),
          (17, "Top 5 Products by Profit"), (25, "Bottom 5 Products by Profit")]
for row_idx, text in labels:
    cell = ws_tb.cell(row=row_idx, column=1, value=text)
    cell.font = Font(bold=True, size=12, color="FFFFFF")
    cell.fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")

# Chart 1: Profit by Region
ws_r = wb["Pivot_Region"]
chart1 = BarChart()
chart1.title = "Net Sales vs Profit by Region (INR)"
chart1.y_axis.title = "INR"
data1 = Reference(ws_r, min_col=2, max_col=4, min_row=1, max_row=ws_r.max_row)
cats1 = Reference(ws_r, min_col=1, min_row=2, max_row=ws_r.max_row)
chart1.add_data(data1, titles_from_data=True)
chart1.set_categories(cats1)
ws_r.add_chart(chart1, "F2")

# Chart 2: Profit by Category
ws_c = wb["Pivot_Category"]
chart2 = BarChart()
chart2.title = "Profit by Category (INR)"
chart2.y_axis.title = "INR"
data2 = Reference(ws_c, min_col=4, max_col=4, min_row=1, max_row=ws_c.max_row)
cats2 = Reference(ws_c, min_col=1, min_row=2, max_row=ws_c.max_row)
chart2.add_data(data2, titles_from_data=True)
chart2.set_categories(cats2)
ws_c.add_chart(chart2, "F2")

# Chart 3: Monthly Profit Trend
ws_m = wb["Pivot_Month"]
chart3 = LineChart()
chart3.title = "Monthly Net Sales & Profit Trend (INR)"
chart3.y_axis.title = "INR"
data3 = Reference(ws_m, min_col=2, max_col=3, min_row=1, max_row=ws_m.max_row)
cats3 = Reference(ws_m, min_col=1, min_row=2, max_row=ws_m.max_row)
chart3.add_data(data3, titles_from_data=True)
chart3.set_categories(cats3)
ws_m.add_chart(chart3, "E2")

# Format Written_Insights column widths
ws_i = wb["Written_Insights"]
ws_i.column_dimensions["A"].width = 30
ws_i.column_dimensions["B"].width = 95
for row in ws_i.iter_rows(min_row=2, max_row=6, min_col=2, max_col=2):
    for cell in row:
        cell.alignment = Alignment(wrap_text=True, vertical="center")

wb.save(excel_file)
print(f"Created {excel_file} successfully!")
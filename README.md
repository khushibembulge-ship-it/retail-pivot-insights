# Retail Chain Profit Insights (Pivot Table Dashboard)

**Live Demo:** https://khushibembulge-ship-it.github.io/retail-pivot-insights/

## Client Story
A multi-region retail chain wanted to understand which **stores, regions, categories, and products** drive profit—and where discounting or low-margin items are hurting overall returns.

## What Is Included
- **300-row realistic dataset** (`generate_data.py` → `retail_sales.csv`) spanning 4 Indian regions, 12 stores, 12 products, and 6 months (July–December 2026).
- **Excel Report** (`build_excel.py` → `retail_profit_insights.xlsx`) featuring:
  - 3 pivot summary sheets with embedded charts (**Profit by Region**, **Profit by Category**, **Monthly Trend**)
  - **Top 5 & Bottom 5** Stores and Products by Profit
  - **5 Written Insights** sheet
- **Interactive Web Dashboard** (`index.html`, `style.css`, `app.js`) hosted on GitHub Pages with live **Region and Month slicers** (stretch goal).
- **SQL Analytics** (`queries.sql`) replicating the pivot summaries and store rankings in SQL.

## 5 Key Written Insights
1. **Regional Profit Leader:** One region consistently drives the highest total profit and should be prioritised for store expansion.
2. **Store Performance Gap:** Top 5 stores generate steady margin, while Bottom 5 stores need audits for heavy discounting and slow-moving stock.
3. **Hero Category:** Core high-margin categories outperform accessories on profit per unit sold.
4. **Product Winners vs Losers:** Repricing or bundling Bottom 5 products with Top 5 sellers can lift overall net margin.
5. **Seasonal Peak Planning:** Stock high-demand, high-margin items ahead of the peak profit month to prevent stockouts.

## How to Run Locally
1. Generate dataset: `py generate_data.py`
2. Build Excel report: `py -m pip install pandas openpyxl` then `py build_excel.py`
3. Open `index.html` via a local server or view the live GitHub Pages link above.

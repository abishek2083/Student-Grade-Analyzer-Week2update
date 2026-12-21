# Sales Data Analysis Using Python — Week 2
**Author:** Abishek PV | **Department:** AIML

## Objective
Explore sales trends, product performance and sales by city using Python, Pandas, NumPy and Matplotlib.

## Dataset
The two included CSVs are **synthetic practice data**, not real company records. They let the project run immediately and demonstrate combining multiple CSV files.

For a real public retail dataset, download Tableau's Sample - Superstore from:
https://public.tableau.com/app/learn/sample-data

Place the CSV in `data/raw/`. The script expects columns `Order Date`, `Product`, `City`, `Quantity`, and `Sales`. If using Tableau's file, rename `Product Name` to `Product` (or update the required column name in the script). Multiple CSVs in the folder are automatically combined.

## Structure
- `analyze_sales.py` — cleaning, analysis and charts
- `sales_analysis_colab.ipynb` — notebook version for Colab/Jupyter
- `data/raw/` — input CSV files
- `outputs/charts/` — generated PNG charts
- `outputs/reports/` — generated CSV summaries
- `requirements.txt` — Python dependencies

## Run in VS Code (Windows)
1. Extract the ZIP and open the folder in VS Code.
2. In Terminal, run `python -m pip install -r requirements.txt`
3. Run `python analyze_sales.py`
4. Check `outputs/charts/` and `outputs/reports/`.

## Run in Google Colab
Upload the notebook and the CSV files while preserving the `data/raw/` folder structure, then run the notebook cells from top to bottom. You may also use `!pip install pandas numpy matplotlib` in a cell.

## What the project does
- Reads and combines multiple CSV files with Pandas.
- Cleans whitespace, parses dates, converts numeric columns, fills missing numeric values, drops invalid essential rows and removes duplicates.
- Calculates total sales, units sold, average sale, monthly sales, top products and sales by city/category.
- Creates Matplotlib line and bar charts.
- Exports monthly, product and city summaries as CSV files.

## Concepts used
Pandas `read_csv`, `concat`, `groupby`, `sum`, `sort_values`, `fillna`, `dropna`, `drop_duplicates`; NumPy-backed numerical operations; Matplotlib plotting; Python functions, loops, paths and exception handling.

**Before final submission:** use a public real-world-style dataset, update the dataset source in this README, run the project again, and commit the charts/reports if requested by your internship.

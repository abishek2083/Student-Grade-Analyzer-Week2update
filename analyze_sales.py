from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
CHARTS = ROOT / "outputs" / "charts"
REPORTS = ROOT / "outputs" / "reports"

def load_and_clean():
    files = sorted(RAW.glob("*.csv"))
    if not files:
        raise FileNotFoundError(f"Add sales CSV files to {RAW}")
    frames = [pd.read_csv(f) for f in files]
    df = pd.concat(frames, ignore_index=True)
    df.columns = df.columns.astype(str).str.strip()
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype("string").str.strip()

    required = ["Order Date", "Product", "City", "Quantity", "Sales"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    for col in ["Quantity", "Sales", "Unit Price", "Discount"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    for col in ["Quantity", "Sales"]:
        median = df[col].median()
        df[col] = df[col].fillna(0 if pd.isna(median) else median)
    df = df.dropna(subset=["Order Date", "Product", "City"]).drop_duplicates()
    if df.empty:
        raise ValueError("No valid records remain after cleaning.")
    df["Month"] = df["Order Date"].dt.to_period("M").astype(str)
    return df

def analyze(df):
    CHARTS.mkdir(parents=True, exist_ok=True)
    REPORTS.mkdir(parents=True, exist_ok=True)
    monthly = df.groupby("Month")["Sales"].sum().sort_index()
    products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)
    cities = df.groupby("City")["Sales"].sum().sort_values(ascending=False)
    print("\n====== SALES ANALYSIS SUMMARY ======")
    print(f"Rows analysed : {len(df):,}")
    print(f"Total sales   : {df['Sales'].sum():,.2f}")
    print(f"Units sold    : {df['Quantity'].sum():,.0f}")
    print(f"Average sale  : {df['Sales'].mean():,.2f}")
    print(f"Top product   : {products.index[0]} ({products.iloc[0]:,.2f})")
    print(f"Top city      : {cities.index[0]} ({cities.iloc[0]:,.2f})")
    monthly.rename("Sales").to_csv(REPORTS/"monthly_sales.csv")
    products.rename("Sales").to_csv(REPORTS/"product_performance.csv")
    cities.rename("Sales").to_csv(REPORTS/"city_performance.csv")

    plt.figure(figsize=(11,5))
    monthly.plot(marker="o", title="Monthly Sales Trend")
    plt.xlabel("Month"); plt.ylabel("Sales"); plt.xticks(rotation=60)
    plt.tight_layout(); plt.savefig(CHARTS/"monthly_sales_trend.png", dpi=150); plt.close()

    plt.figure(figsize=(10,5))
    products.head(10).sort_values().plot(kind="barh", title="Top 10 Products by Sales")
    plt.xlabel("Sales"); plt.tight_layout()
    plt.savefig(CHARTS/"top_products.png", dpi=150); plt.close()

    plt.figure(figsize=(10,5))
    cities.sort_values().plot(kind="barh", title="Sales by City")
    plt.xlabel("Sales"); plt.tight_layout()
    plt.savefig(CHARTS/"sales_by_city.png", dpi=150); plt.close()

    if "Category" in df.columns:
        category = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
        plt.figure(figsize=(8,5))
        category.plot(kind="bar", title="Sales by Category")
        plt.ylabel("Sales"); plt.xticks(rotation=25, ha="right")
        plt.tight_layout(); plt.savefig(CHARTS/"sales_by_category.png", dpi=150); plt.close()
    print("\nCharts saved to outputs/charts/ and CSV reports to outputs/reports/.")

if __name__ == "__main__":
    print("Loading and cleaning CSV files...")
    data = load_and_clean()
    print(f"Successfully loaded {len(data)} clean records.")
    analyze(data)

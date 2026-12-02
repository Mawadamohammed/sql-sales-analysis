"""Runs the SQL files in sql/ against shop.db and builds a report.

Outputs (in output/): sales_report.xlsx, monthly_revenue.png, summary.md
Run: python analyze.py
"""
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")          # draw charts without opening a window
import matplotlib.pyplot as plt
import pandas as pd

QUERIES = ["monthly_revenue", "top_products", "revenue_by_city", "top_customers"]

con = sqlite3.connect("shop.db")
results = {name: pd.read_sql_query(Path(f"sql/{name}.sql").read_text(encoding="utf-8"), con) for name in QUERIES}

# Check: the three views of total revenue must agree
total = con.execute(
    "SELECT ROUND(SUM(oi.quantity * p.price), 2) FROM order_items oi JOIN products p USING(product_id)"
).fetchone()[0]
assert round(results["monthly_revenue"]["revenue"].sum(), 2) == total
assert round(results["top_products"]["revenue"].sum(), 2) == total
assert round(results["revenue_by_city"]["revenue"].sum(), 2) == total
n_orders = con.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
con.close()

out = Path("output")
out.mkdir(exist_ok=True)

with pd.ExcelWriter(out / "sales_report.xlsx") as writer:
    for name, df in results.items():
        df.to_excel(writer, sheet_name=name, index=False)

monthly = results["monthly_revenue"]
plt.figure(figsize=(7, 4))
plt.bar(monthly["month"], monthly["revenue"], color="#38bdf8")
plt.title("Monthly revenue (fake data)")
plt.ylabel("Revenue (EGP)")
plt.tight_layout()
plt.savefig(out / "monthly_revenue.png", dpi=150)
plt.close()

best_month = monthly.loc[monthly["revenue"].idxmax()]
best_product = results["top_products"].iloc[0]
best_city = results["revenue_by_city"].iloc[0]
summary = f"""# Sales summary (fake data)

- Total revenue: {total:,.0f} EGP from {n_orders} orders
- Best month: {best_month['month']} ({best_month['revenue']:,.0f} EGP)
- Top product by revenue: {best_product['product']} ({best_product['revenue']:,.0f} EGP)
- Top city by revenue: {best_city['city']} ({best_city['revenue']:,.0f} EGP)
"""
(out / "summary.md").write_text(summary, encoding="utf-8")
print(summary)
print("Saved output/sales_report.xlsx, output/monthly_revenue.png, output/summary.md")

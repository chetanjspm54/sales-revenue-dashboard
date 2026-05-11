
---

## **FILE 2: `dashboard.py`**
*(Copy this code below - paste into GitHub file named dashboard.py)*

```python
import pandas as pd
import random
from datetime import datetime, timedelta
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Generate 200 sales records
products = {"Laptop":75000, "Monitor":18000, "Keyboard":1200, "Mouse":850, "Headphones":3500, "Printer":12000, "Desk Chair":6500, "Standing Desk":22000}
data = []
start = datetime(2024,1,1)

for i in range(200):
    product = random.choice(list(products.keys()))
    price = products[product]
    qty = random.randint(1,5)
    discount = random.choice([0,5,10,15])
    revenue = qty * price * (1 - discount/100)
    days = random.randint(0,365)
    
    data.append({
        "date": (start + timedelta(days=days)).strftime("%Y-%m-%d"),
        "product": product,
        "category": "Electronics" if product in ["Laptop","Monitor","Keyboard","Mouse","Headphones","Printer"] else "Furniture",
        "quantity": qty,
        "revenue": round(revenue,2),
        "region": random.choice(["North","South","East","West"]),
        "status": random.choice(["Completed","Completed","Completed","Pending"])
    })

df = pd.DataFrame(data)
df.to_csv("sales_data.csv", index=False)

# Calculate KPIs
completed = df[df["status"] == "Completed"]
total_revenue = completed["revenue"].sum()
total_orders = len(completed)
avg_order = total_revenue / total_orders
total_units = completed["quantity"].sum()
top_product = completed.groupby("product")["revenue"].sum().idxmax()

print("="*40)
print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Total Orders: {total_orders}")
print(f"Avg Order: ₹{avg_order:,.2f}")
print(f"Units Sold: {total_units}")
print(f"Top Product: {top_product}")
print("="*40)

# Create dashboard
monthly = completed.copy()
monthly["month"] = pd.to_datetime(monthly["date"]).dt.strftime("%b %Y")
monthly_revenue = monthly.groupby("month")["revenue"].sum().reset_index()
product_revenue = completed.groupby("product")["revenue"].sum().sort_values(ascending=True).tail(8).reset_index()
region_revenue = completed.groupby("region")["revenue"].sum().reset_index()
category_revenue = completed.groupby("category")["revenue"].sum().reset_index()

fig = make_subplots(rows=3, cols=2, subplot_titles=("Monthly Revenue", "Revenue by Region", "Top 8 Products", "Revenue by Category", "Daily Revenue", ""))

fig.add_trace(go.Scatter(x=monthly_revenue["month"], y=monthly_revenue["revenue"], mode="lines+markers", name="Revenue"), row=1, col=1)
fig.add_trace(go.Pie(labels=region_revenue["region"], values=region_revenue["revenue"], name="Region"), row=1, col=2)
fig.add_trace(go.Bar(x=product_revenue["revenue"], y=product_revenue["product"], orientation="h", name="Products"), row=2, col=1)
fig.add_trace(go.Pie(labels=category_revenue["category"], values=category_revenue["revenue"], name="Category"), row=2, col=2)

daily = completed.groupby("date")["revenue"].sum().reset_index().sort_values("date").tail(30)
fig.add_trace(go.Scatter(x=daily["date"], y=daily["revenue"], mode="lines+markers", name="Daily"), row=3, col=1)

fig.update_layout(title="Sales Dashboard 2024", height=900, showlegend=True)
fig.write_html("dashboard.html")
print("✅ dashboard.html created - Open in browser")

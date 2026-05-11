import pandas as pd
import random
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ============================================
# GENERATE SAMPLE DATA
# ============================================
print("Generating sales data...")

products = {
    "Laptop": 75000, "Monitor": 18000, "Keyboard": 1200, "Mouse": 850,
    "Headphones": 3500, "Printer": 12000, "Desk Chair": 6500, "Standing Desk": 22000
}

data = []
start_date = datetime(2024, 1, 1)

for i in range(200):
    product = random.choice(list(products.keys()))
    price = products[product]
    qty = random.randint(1, 5)
    discount = random.choice([0, 5, 10, 15])
    revenue = qty * price * (1 - discount/100)
    days = random.randint(0, 365)
    
    data.append({
        "date": (start_date + timedelta(days=days)).strftime("%Y-%m-%d"),
        "product": product,
        "category": "Electronics" if product in ["Laptop","Monitor","Keyboard","Mouse","Headphones","Printer"] else "Furniture",
        "quantity": qty,
        "revenue": round(revenue, 2),
        "region": random.choice(["North","South","East","West"]),
        "status": random.choice(["Completed","Completed","Completed","Pending"])
    })

df = pd.DataFrame(data)
df.to_csv("sales_data.csv", index=False)
print(f"✅ Created {len(df)} sales records")

# ============================================
# CALCULATE KPIS
# ============================================
completed = df[df["status"] == "Completed"]
total_revenue = completed["revenue"].sum()
total_orders = len(completed)
avg_order = total_revenue / total_orders
total_units = completed["quantity"].sum()
top_product = completed.groupby("product")["revenue"].sum().idxmax()

print("\n" + "="*40)
print("KEY PERFORMANCE INDICATORS")
print("="*40)
print(f"Total Revenue:    ₹{total_revenue:,.2f}")
print(f"Total Orders:     {total_orders}")
print(f"Avg Order Value:  ₹{avg_order:,.2f}")
print(f"Total Units Sold: {total_units}")
print(f"Top Product:      {top_product}")
print("="*40)

# ============================================
# CREATE DASHBOARD
# ============================================
print("\nCreating dashboard...")

# Prepare data for charts
monthly = completed.copy()
monthly["month"] = pd.to_datetime(monthly["date"]).dt.strftime("%b %Y")
monthly_revenue = monthly.groupby("month")["revenue"].sum().reset_index()

product_revenue = completed.groupby("product")["revenue"].sum().sort_values(ascending=True).tail(8).reset_index()
region_revenue = completed.groupby("region")["revenue"].sum().reset_index()
category_revenue = completed.groupby("category")["revenue"].sum().reset_index()

# Create dashboard with subplots
fig = make_subplots(
    rows=3, cols=2,
    subplot_titles=("Monthly Revenue Trend", "Revenue by Region", 
                   "Top 8 Products", "Revenue by Category", 
                   "Sales Performance", ""),
    specs=[[{"type": "scatter"}, {"type": "pie"}],
           [{"type": "bar"}, {"type": "pie"}],
           [{"type": "bar"}, {"type": "scatter"}]]
)

# Chart 1: Monthly revenue line
fig.add_trace(go.Scatter(x=monthly_revenue["month"], y=monthly_revenue["revenue"], 
                         mode="lines+markers", name="Monthly Revenue"), row=1, col=1)

# Chart 2: Region pie
fig.add_trace(go.Pie(labels=region_revenue["region"], values=region_revenue["revenue"], 
                     name="Region"), row=1, col=2)

# Chart 3: Top products bar
fig.add_trace(go.Bar(x=product_revenue["revenue"], y=product_revenue["product"], 
                     orientation="h", name="Product Revenue"), row=2, col=1)

# Chart 4: Category pie
fig.add_trace(go.Pie(labels=category_revenue["category"], values=category_revenue["revenue"], 
                     name="Category"), row=2, col=2)

# Chart 5: Daily revenue scatter
daily_revenue = completed.groupby("date")["revenue"].sum().reset_index().tail(30)
fig.add_trace(go.Scatter(x=daily_revenue["date"], y=daily_revenue["revenue"], 
                         mode="markers", name="Daily Revenue"), row=3, col=1)

# Update layout
fig.update_layout(title="Sales & Revenue Dashboard 2024", 
                  height=1000, 
                  showlegend=True,
                  template="plotly_white")

fig.write_html("dashboard.html")
print("✅ Dashboard created: dashboard.html")
print("\n📊 Open 'dashboard.html' in your browser to see the interactive dashboard!")

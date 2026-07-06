"""
Global Superstore Sales Analysis
Portfolio project: full data analysis workflow (clean -> explore -> analyze -> visualize -> recommend)
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

# ---------- 1. LOAD & CLEAN ----------
df = pd.read_csv('superstore.csv', encoding='utf-8-sig')
df['Order Date'] = pd.to_datetime(df['Order Date'], format='%m/%d/%Y')
df['Ship Date'] = pd.to_datetime(df['Ship Date'], format='%m/%d/%Y')
df['Order Month'] = df['Order Date'].dt.to_period('M').astype(str)
df['Profit Margin'] = df['Profit'] / df['Sales']

print("=== Dataset Overview ===")
print(f"Rows: {len(df)}, Columns: {len(df.columns)}")
print(f"Date range: {df['Order Date'].min().date()} to {df['Order Date'].max().date()}")
print(f"Missing values (non-zero cols):\n{df.isnull().sum()[df.isnull().sum() > 0]}\n")

# ---------- 2. KEY METRICS ----------
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
overall_margin = total_profit / total_sales

print("=== Headline Numbers ===")
print(f"Total Sales: ${total_sales:,.0f}")
print(f"Total Profit: ${total_profit:,.0f}")
print(f"Overall Margin: {overall_margin:.1%}\n")

# ---------- 3. CATEGORY ANALYSIS ----------
cat = df.groupby('Category').agg(
    Sales=('Sales', 'sum'),
    Profit=('Profit', 'sum'),
    Orders=('Order ID', 'nunique')
)
cat['Margin'] = cat['Profit'] / cat['Sales']
cat = cat.sort_values('Profit', ascending=False)
print("=== By Category ===")
print(cat, "\n")

# ---------- 4. REGION ANALYSIS ----------
region = df.groupby('Region').agg(
    Sales=('Sales', 'sum'),
    Profit=('Profit', 'sum')
)
region['Margin'] = region['Profit'] / region['Sales']
region_sorted = region.sort_values('Profit')
print("=== Bottom 5 Regions by Profit ===")
print(region_sorted.head(5), "\n")
print("=== Top 5 Regions by Profit ===")
print(region_sorted.tail(5), "\n")

# ---------- 5. DISCOUNT vs PROFIT ----------
discount_bins = pd.cut(df['Discount'], bins=[-0.01, 0, 0.1, 0.2, 0.3, 1.0],
                        labels=['0%', '0-10%', '10-20%', '20-30%', '30%+'])
disc_analysis = df.groupby(discount_bins, observed=True).agg(
    Avg_Margin=('Profit Margin', 'mean'),
    Orders=('Order ID', 'nunique'),
    Total_Profit=('Profit', 'sum')
)
print("=== Discount Level vs Profit Margin ===")
print(disc_analysis, "\n")

# ---------- 6. MONTHLY TREND ----------
monthly = df.groupby('Order Month').agg(Sales=('Sales', 'sum'), Profit=('Profit', 'sum')).reset_index()

# ---------- 7. TOP/BOTTOM SUB-CATEGORIES ----------
subcat = df.groupby('Sub-Category').agg(Sales=('Sales', 'sum'), Profit=('Profit', 'sum'))
subcat['Margin'] = subcat['Profit'] / subcat['Sales']
subcat_sorted = subcat.sort_values('Profit')
print("=== Least Profitable Sub-Categories ===")
print(subcat_sorted.head(5), "\n")

# ============ VISUALIZATIONS ============
plt.style.use('seaborn-v0_8-whitegrid')

# Chart 1: Monthly sales & profit trend
fig, ax1 = plt.subplots(figsize=(10, 5))
ax1.plot(monthly['Order Month'], monthly['Sales'], marker='o', label='Sales', color='#2563eb')
ax1.plot(monthly['Order Month'], monthly['Profit'], marker='o', label='Profit', color='#16a34a')
ax1.set_title('Monthly Sales & Profit Trend (2013-2014)', fontsize=13, fontweight='bold')
ax1.set_ylabel('USD')
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
plt.xticks(rotation=45, ha='right')
ax1.legend()
plt.tight_layout()
plt.savefig('chart_monthly_trend.png', dpi=150)
plt.close()

# Chart 2: Category profit margin comparison
fig, ax2 = plt.subplots(figsize=(8, 5))
colors = ['#16a34a' if m > 0.15 else '#f59e0b' if m > 0.1 else '#dc2626' for m in cat['Margin']]
ax2.bar(cat.index, cat['Margin'] * 100, color=colors)
ax2.set_title('Profit Margin by Category', fontsize=13, fontweight='bold')
ax2.set_ylabel('Profit Margin (%)')
for i, v in enumerate(cat['Margin'] * 100):
    ax2.text(i, v + 0.3, f'{v:.1f}%', ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('chart_category_margin.png', dpi=150)
plt.close()

# Chart 3: Discount vs margin
fig, ax3 = plt.subplots(figsize=(8, 5))
ax3.bar(disc_analysis.index.astype(str), disc_analysis['Avg_Margin'] * 100, color='#7c3aed')
ax3.axhline(0, color='black', linewidth=0.8)
ax3.set_title('Average Profit Margin by Discount Level', fontsize=13, fontweight='bold')
ax3.set_ylabel('Avg Profit Margin (%)')
ax3.set_xlabel('Discount Level')
plt.tight_layout()
plt.savefig('chart_discount_margin.png', dpi=150)
plt.close()

# Chart 4: Regional profit (top/bottom)
fig, ax4 = plt.subplots(figsize=(9, 6))
combined = pd.concat([region_sorted.head(5), region_sorted.tail(5)])
colors4 = ['#dc2626'] * 5 + ['#16a34a'] * 5
ax4.barh(combined.index, combined['Profit'], color=colors4)
ax4.set_title('Lowest vs Highest Profit Regions', fontsize=13, fontweight='bold')
ax4.set_xlabel('Total Profit (USD)')
plt.tight_layout()
plt.savefig('chart_region_profit.png', dpi=150)
plt.close()

print("Charts saved: chart_monthly_trend.png, chart_category_margin.png, chart_discount_margin.png, chart_region_profit.png")

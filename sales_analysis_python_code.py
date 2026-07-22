# ============================================================
# SALES DATA ANALYSIS - INTERNSHIP PROJECT
# Author: [Your Name]
# Tech: Python (Pandas, Matplotlib, Seaborn)
# Dataset: Indian Sales Data 2023
# ============================================================

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
from matplotlib.patheffects import withStroke
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ============================================================
# DESIGN SYSTEM — consistent modern palette across every chart
# ============================================================
INK        = '#1F2A37'   # near-black text
SUBTLE     = '#6B7280'   # muted gray text
BG         = '#FAFAF8'   # warm off-white background
CARD_BG    = '#FFFFFF'
GRID       = '#E5E1DA'

PALETTE = ['#1B4B5A', '#2E8B8B', '#D97B4F', '#E8B84B', '#7C6D9B']   # deep teal, teal, terracotta, gold, plum
KPI_COLORS = ['#1B4B5A', '#2E8B8B', '#D97B4F', '#7C6D9B', '#B0473E', '#3E7C4A']

plt.rcParams['figure.facecolor'] = BG
plt.rcParams['axes.facecolor']   = CARD_BG
plt.rcParams['font.family']      = 'DejaVu Sans'
plt.rcParams['text.color']       = INK
plt.rcParams['axes.edgecolor']   = GRID
plt.rcParams['axes.labelcolor']  = INK
plt.rcParams['xtick.color']      = SUBTLE
plt.rcParams['ytick.color']      = SUBTLE
sns.set_theme(style="white")


def style_axes(ax, grid_axis='y'):
    """Common clean look: no top/right spine, soft grid, muted ticks."""
    for spine in ['top', 'right']:
        ax.spines[spine].set_visible(False)
    for spine in ['left', 'bottom']:
        ax.spines[spine].set_color(GRID)
    ax.grid(axis=grid_axis, color=GRID, linewidth=0.9, alpha=0.9, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)


def add_title(ax, text, fig=None):
    ax.set_title(text, fontsize=15, fontweight='bold', color=INK, pad=16, loc='left')


# Folder jahan yeh script hai (input CSV isi folder mein honi chahiye)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Saari PNG charts ek alag "charts" subfolder mein banengi (root folder saaf rahega)
CHARTS_DIR = os.path.join(BASE_DIR, 'charts')
os.makedirs(CHARTS_DIR, exist_ok=True)
OUTPUT = os.path.join(CHARTS_DIR, '')  # trailing slash-equivalent, chart filenames isi se concat honge

# Cleaned CSV/Excel ek alag "data" subfolder mein rahenge (input CSV bhi yahin se padhi jayegi)
DATA_DIR = os.path.join(BASE_DIR, 'data')
os.makedirs(DATA_DIR, exist_ok=True)
DATA_OUTPUT = os.path.join(DATA_DIR, '')

# ============================================================
# STEP 1: LOAD DATA
# ============================================================
print("=" * 55)
print("   SALES DATA ANALYSIS - INTERNSHIP PROJECT")
print("=" * 55)

df = pd.read_csv(os.path.join(DATA_DIR, 'cleaned_sales_data.csv'))
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Month'] = df['Order_Date'].dt.month
df['Month_Name'] = df['Order_Date'].dt.strftime('%b')
df['Quarter'] = df['Order_Date'].dt.quarter.map({1:'Q1',2:'Q2',3:'Q3',4:'Q4'})

print("\n📦 DATASET INFO")
print(f"   Total Orders   : {len(df)}")
print(f"   Columns        : {list(df.columns)}")
print(f"   Date Range     : {df['Order_Date'].min().date()} to {df['Order_Date'].max().date()}")
print(f"   Missing Values : {df.isnull().sum().sum()}")

# ============================================================
# STEP 2: KEY METRICS
# ============================================================
total_sales    = df['Sales'].sum()
total_profit   = df['Profit'].sum()
total_orders   = len(df)
total_qty      = df['Quantity'].sum()
avg_order_val  = df['Sales'].mean()
profit_margin  = (total_profit / total_sales) * 100

print("\n📊 KEY BUSINESS METRICS")
print(f"   Total Revenue  : ₹{total_sales:,.0f}")
print(f"   Total Profit   : ₹{total_profit:,.0f}")
print(f"   Profit Margin  : {profit_margin:.1f}%")
print(f"   Total Orders   : {total_orders}")
print(f"   Total Qty Sold : {total_qty}")
print(f"   Avg Order Value: ₹{avg_order_val:,.0f}")

# ============================================================
# CHART 1: KPI SUMMARY CARDS — modern rounded card design
# ============================================================
kpis = [
    ("kpi1_total_revenue",   "TOTAL REVENUE",   f"₹{total_sales/1e7:.2f} Cr"),
    ("kpi2_total_profit",    "TOTAL PROFIT",    f"₹{total_profit/1e6:.1f} L"),
    ("kpi3_profit_margin",   "PROFIT MARGIN",   f"{profit_margin:.1f}%"),
    ("kpi4_total_orders",    "TOTAL ORDERS",    f"{total_orders}"),
    ("kpi5_units_sold",      "UNITS SOLD",      f"{total_qty:,}"),
    ("kpi6_avg_order_value", "AVG ORDER VALUE", f"₹{avg_order_val:,.0f}"),
]

for (fname, title, value), color in zip(kpis, KPI_COLORS):
    fig, ax = plt.subplots(figsize=(4.2, 2.6))
    fig.patch.set_facecolor(BG)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.axis('off')

    # rounded card
    card = FancyBboxPatch((0.03, 0.06), 0.94, 0.88,
                           boxstyle="round,pad=0,rounding_size=0.07",
                           linewidth=0, facecolor=color, zorder=1)
    ax.add_patch(card)
    # top accent stripe (slightly lighter)
    ax.add_patch(FancyBboxPatch((0.03, 0.86), 0.94, 0.08,
                                 boxstyle="round,pad=0,rounding_size=0.07",
                                 linewidth=0, facecolor='white', alpha=0.12, zorder=2))

    ax.text(0.5, 0.55, value, ha='center', va='center',
            fontsize=27, fontweight='bold', color='white', zorder=3)
    ax.text(0.5, 0.22, title, ha='center', va='center',
            fontsize=11, color='white', alpha=0.85, zorder=3,
            fontweight='bold')

    plt.savefig(OUTPUT + f'chart1_{fname}.png', dpi=150, bbox_inches='tight', facecolor=BG)
    plt.close()
print("\n✅ Chart 1 saved: 6 separate KPI Card images")

# ============================================================
# CHART 2: MONTHLY SALES TREND
# ============================================================
monthly = df.groupby(['Month', 'Month_Name'])[['Sales','Profit']].sum().reset_index()
monthly = monthly.sort_values('Month')

fig, ax = plt.subplots(figsize=(14, 5.5))
style_axes(ax)
ax.plot(monthly['Month_Name'], monthly['Sales']/1e5, marker='o', linewidth=2.8,
        color=PALETTE[0], markersize=8, label='Sales (₹ Lakh)', zorder=3,
        markerfacecolor='white', markeredgewidth=2, markeredgecolor=PALETTE[0])
ax.fill_between(range(len(monthly)), monthly['Sales']/1e5, alpha=0.08, color=PALETTE[0], zorder=1)
ax2 = ax.twinx()
ax2.plot(monthly['Month_Name'], monthly['Profit']/1e5, marker='s', linewidth=2.5,
         color=PALETTE[2], markersize=7, linestyle='--', label='Profit (₹ Lakh)', zorder=3,
         markerfacecolor='white', markeredgewidth=2, markeredgecolor=PALETTE[2])
for spine in ['top', 'right']:
    ax2.spines[spine].set_visible(False)
ax2.tick_params(length=0)
add_title(ax, 'Monthly Sales & Profit Trend (2023)')
ax.set_xlabel('Month', fontsize=11, color=SUBTLE)
ax.set_ylabel('Sales (₹ Lakh)', color=PALETTE[0], fontsize=11, fontweight='bold')
ax2.set_ylabel('Profit (₹ Lakh)', color=PALETTE[2], fontsize=11, fontweight='bold')
lines1, labels1 = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
leg = ax.legend(lines1+lines2, labels1+labels2, loc='upper left', frameon=False)
plt.tight_layout()
plt.savefig(OUTPUT + 'chart2_monthly_trend.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 2 saved: Monthly Trend")

# ============================================================
# CHART 3: CATEGORY-WISE SALES & PROFIT (split into 2 files)
# ============================================================
cat = df.groupby('Category')[['Sales','Profit']].sum().sort_values('Sales', ascending=False).reset_index()

# 3a: Bar chart
fig, ax = plt.subplots(figsize=(8, 6))
style_axes(ax)
bars = ax.bar(cat['Category'], cat['Sales']/1e6, color=PALETTE, edgecolor='none', width=0.6, zorder=3)
add_title(ax, 'Sales by Category (₹ Million)')
ax.set_xlabel('')
ax.set_ylabel('Sales (₹ Million)', fontsize=11, color=SUBTLE)
for bar, val in zip(bars, cat['Sales']/1e6):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.8,
             f'₹{val:.1f}M', ha='center', va='bottom', fontsize=10.5, fontweight='bold', color=INK)
ax.tick_params(axis='x', rotation=10)
plt.tight_layout()
plt.savefig(OUTPUT + 'chart3a_category_sales_bar.png', dpi=150, bbox_inches='tight')
plt.close()

# 3b: Donut chart (cleaner than plain pie)
fig, ax = plt.subplots(figsize=(7.5, 7.5))
wedges, texts, autotexts = ax.pie(
    cat['Sales'], labels=cat['Category'], autopct='%1.1f%%',
    colors=PALETTE, startangle=90, pctdistance=0.8,
    wedgeprops={'edgecolor': BG, 'linewidth': 3, 'width': 0.45},
    textprops={'fontsize': 11, 'color': INK}
)
for at in autotexts:
    at.set_fontsize(10.5); at.set_fontweight('bold'); at.set_color('white')
ax.set_title('Revenue Share by Category', fontsize=15, fontweight='bold', color=INK, pad=16)
ax.text(0, 0, f'₹{total_sales/1e7:.1f} Cr\nTotal', ha='center', va='center',
        fontsize=13, fontweight='bold', color=INK)
plt.tight_layout()
plt.savefig(OUTPUT + 'chart3b_category_revenue_share.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 3 saved: 2 separate Category Analysis images")

# ============================================================
# CHART 4: REGION-WISE PERFORMANCE (split into 2 files)
# ============================================================
reg = df.groupby('Region')[['Sales','Profit','Quantity']].sum().reset_index()
reg['Profit_Margin'] = (reg['Profit']/reg['Sales']*100).round(1)
reg = reg.sort_values('Sales', ascending=True)

# 4a: Horizontal bar
fig, ax = plt.subplots(figsize=(8, 6))
style_axes(ax, grid_axis='x')
hbars = ax.barh(reg['Region'], reg['Sales']/1e6, color=PALETTE[:len(reg)], edgecolor='none', height=0.6, zorder=3)
add_title(ax, 'Region-wise Total Sales')
ax.set_xlabel('Sales (₹ Million)', fontsize=11, color=SUBTLE)
for bar, val in zip(hbars, reg['Sales']/1e6):
    ax.text(val+0.3, bar.get_y()+bar.get_height()/2,
             f'₹{val:.1f}M', va='center', fontsize=10.5, fontweight='bold', color=INK)
plt.tight_layout()
plt.savefig(OUTPUT + 'chart4a_region_sales.png', dpi=150, bbox_inches='tight')
plt.close()

# 4b: Sales vs profit vs margin
fig, ax = plt.subplots(figsize=(9, 6))
style_axes(ax)
x = np.arange(len(reg))
w = 0.32
b1 = ax.bar(x-w/2, reg['Sales']/1e6, w, label='Sales (₹M)', color=PALETTE[0], alpha=0.95, zorder=3)
b2 = ax.bar(x+w/2, reg['Profit']/1e5, w, label='Profit ×10 (₹M)', color=PALETTE[2], alpha=0.95, zorder=3)
ax.set_xticks(x); ax.set_xticklabels(reg['Region'])
add_title(ax, 'Sales vs Profit by Region')
ax.set_ylabel('₹ Million', fontsize=11, color=SUBTLE)
ax.legend(loc='upper left', frameon=False)
ax_m = ax.twinx()
ax_m.plot(x, reg['Profit_Margin'], marker='o', linewidth=2.2, color=PALETTE[3],
          markersize=8, label='Margin %', zorder=4, markerfacecolor='white', markeredgewidth=2)
ax_m.set_ylabel('Profit Margin %', color=PALETTE[3], fontsize=11, fontweight='bold')
for spine in ['top', 'right']:
    ax_m.spines[spine].set_visible(False)
ax_m.tick_params(length=0)
ax_m.legend(loc='upper right', frameon=False)
plt.tight_layout()
plt.savefig(OUTPUT + 'chart4b_region_sales_vs_profit.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 4 saved: 2 separate Region Analysis images")

# ============================================================
# CHART 5: TOP 10 PRODUCTS
# ============================================================
top10 = df.groupby('Product')['Sales'].sum().nlargest(10).reset_index()
top10 = top10.sort_values('Sales')

fig, ax = plt.subplots(figsize=(12, 7))
style_axes(ax, grid_axis='x')
n = len(top10)
grad_colors = [PALETTE[0] if i < n-3 else PALETTE[2] for i in range(n)]
bars = ax.barh(top10['Product'], top10['Sales']/1e5, color=grad_colors, edgecolor='none', height=0.62, zorder=3)
for bar, val in zip(bars, top10['Sales']/1e5):
    ax.text(val+0.3, bar.get_y()+bar.get_height()/2,
            f'₹{val:.1f}L', va='center', fontsize=10.5, fontweight='bold', color=INK)
add_title(ax, 'Top 10 Best-Selling Products by Revenue')
ax.set_xlabel('Sales (₹ Lakh)', fontsize=11, color=SUBTLE)
ax.set_xlim(0, top10['Sales'].max()/1e5 * 1.2)
plt.tight_layout()
plt.savefig(OUTPUT + 'chart5_top_products.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 5 saved: Top Products")

# ============================================================
# CHART 6: PAYMENT METHOD & CUSTOMER SEGMENT (split into 2 files)
# ============================================================
pay = df.groupby('Payment_Method')['Sales'].sum().reset_index()
seg = df.groupby('Customer_Segment')[['Sales','Profit']].sum().reset_index()

# 6a: Payment donut
fig, ax = plt.subplots(figsize=(7.5, 7.5))
wedges, texts, auto = ax.pie(pay['Sales'], labels=pay['Payment_Method'],
    autopct='%1.1f%%', colors=PALETTE, startangle=90,
    wedgeprops={'width':0.45,'edgecolor':BG,'linewidth':3}, pctdistance=0.8,
    textprops={'fontsize': 11, 'color': INK})
for at in auto: at.set_fontsize(10.5); at.set_fontweight('bold'); at.set_color('white')
ax.set_title('Sales by Payment Method', fontsize=15, fontweight='bold', color=INK, pad=16)
plt.tight_layout()
plt.savefig(OUTPUT + 'chart6a_payment_method.png', dpi=150, bbox_inches='tight')
plt.close()

# 6b: Customer segment grouped bar
fig, ax = plt.subplots(figsize=(8, 6))
style_axes(ax)
x = np.arange(len(seg))
w = 0.32
b1 = ax.bar(x-w/2, seg['Sales']/1e6, w, label='Sales (₹M)', color=PALETTE[1], alpha=0.95, zorder=3)
b2 = ax.bar(x+w/2, seg['Profit']/1e5, w, label='Profit ×10 (₹M)', color=PALETTE[2], alpha=0.95, zorder=3)
ax.set_xticks(x); ax.set_xticklabels(seg['Customer_Segment'], fontsize=11)
add_title(ax, 'Performance by Customer Segment')
ax.set_ylabel('₹ Million', fontsize=11, color=SUBTLE)
ax.legend(frameon=False)
for bar, val in zip(b1, seg['Sales']/1e6):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.15,
             f'₹{val:.1f}M', ha='center', fontsize=9.5, fontweight='bold', color=INK)
plt.tight_layout()
plt.savefig(OUTPUT + 'chart6b_customer_segment.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 6 saved: 2 separate Payment & Segment images")

# ============================================================
# CHART 7: QUARTERLY PERFORMANCE (split into 3 files)
# ============================================================
qtr = df.groupby('Quarter')[['Sales','Profit','Quantity']].sum().reset_index()

for fname, col, title, symbol in zip(
    ['chart7a_quarterly_sales', 'chart7b_quarterly_profit', 'chart7c_quarterly_units'],
    ['Sales','Profit','Quantity'],
    ['Quarterly Sales','Quarterly Profit','Quarterly Units Sold'],
    ['₹','₹','']
):
    fig, ax = plt.subplots(figsize=(7, 5.5))
    style_axes(ax)
    bars = ax.bar(qtr['Quarter'], qtr[col]/(1e5 if col!='Quantity' else 1),
                  color=PALETTE[:4], edgecolor='none', width=0.55, zorder=3)
    add_title(ax, title)
    ax.set_xlabel('')
    ax.set_ylabel('₹ Lakh' if col!='Quantity' else 'Units', fontsize=11, color=SUBTLE)
    for bar, val in zip(bars, qtr[col]/(1e5 if col!='Quantity' else 1)):
        ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.3,
                f'{symbol}{val:.1f}', ha='center', va='bottom', fontsize=10.5, fontweight='bold', color=INK)
    plt.tight_layout()
    plt.savefig(OUTPUT + f'{fname}.png', dpi=150, bbox_inches='tight')
    plt.close()
print("✅ Chart 7 saved: 3 separate Quarterly Performance images")

# ============================================================
# CHART 8: CORRELATION HEATMAP & DISCOUNT IMPACT (split into 2 files)
# ============================================================
corr_cols = ['Quantity','Unit_Price','Discount_%','Sales','Profit']
corr = df[corr_cols].corr()
mask = np.triu(np.ones_like(corr, dtype=bool))

custom_cmap = sns.blend_palette([PALETTE[2], '#FFFFFF', PALETTE[0]], as_cmap=True)

# 8a: Heatmap
fig, ax = plt.subplots(figsize=(7.2, 6.2))
sns.heatmap(corr, ax=ax, annot=True, fmt='.2f', cmap=custom_cmap,
            mask=mask, square=True, linewidths=2, linecolor=BG,
            annot_kws={'size':11,'weight':'bold'}, cbar_kws={'shrink': 0.8})
ax.set_title('Feature Correlation Heatmap', fontsize=15, fontweight='bold', color=INK, pad=16, loc='left')
ax.tick_params(length=0)
plt.tight_layout()
plt.savefig(OUTPUT + 'chart8a_correlation_heatmap.png', dpi=150, bbox_inches='tight')
plt.close()

# 8b: Discount impact
disc = df.groupby('Discount_%')[['Sales','Profit']].mean().reset_index()
fig, ax = plt.subplots(figsize=(8, 6))
style_axes(ax)
ax.plot(disc['Discount_%'], disc['Sales']/1000, marker='o', color=PALETTE[0],
        label='Avg Sales (₹K)', linewidth=2.5, markersize=8, zorder=3,
        markerfacecolor='white', markeredgewidth=2)
ax.plot(disc['Discount_%'], disc['Profit']/1000, marker='s', color=PALETTE[2],
        label='Avg Profit (₹K)', linewidth=2.5, markersize=7, linestyle='--', zorder=3,
        markerfacecolor='white', markeredgewidth=2)
add_title(ax, 'Discount Impact on Sales & Profit')
ax.set_xlabel('Discount %', fontsize=11, color=SUBTLE)
ax.set_ylabel('Average Value (₹K)', fontsize=11, color=SUBTLE)
ax.legend(frameon=False)
plt.tight_layout()
plt.savefig(OUTPUT + 'chart8b_discount_impact.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 8 saved: 2 separate Correlation & Discount images")

# ============================================================
# EXPORT CLEAN DATA FOR POWER BI
# ============================================================
df_export = df.copy()
df_export['Year'] = df_export['Order_Date'].dt.year
df_export['Month_Num'] = df_export['Order_Date'].dt.month
df_export['Profit_Margin_%'] = ((df_export['Profit']/df_export['Sales'])*100).round(2)
df_export.to_csv(DATA_OUTPUT + 'cleaned_sales_data.csv', index=False)
df_export.to_excel(DATA_OUTPUT + 'cleaned_sales_data.xlsx', index=False)
print("\n✅ Cleaned data exported: CSV + Excel (for Power BI)")

# ============================================================
# PRINT FINAL INSIGHTS
# ============================================================
print("\n" + "="*55)
print("   📋 KEY INSIGHTS & FINDINGS")
print("="*55)
top_cat = df.groupby('Category')['Sales'].sum().idxmax()
top_reg = df.groupby('Region')['Sales'].sum().idxmax()
top_prod = df.groupby('Product')['Sales'].sum().idxmax()
top_pay = df.groupby('Payment_Method')['Sales'].sum().idxmax()
best_month = df.groupby('Month_Name')['Sales'].sum().idxmax()
top_seg = df.groupby('Customer_Segment')['Sales'].sum().idxmax()

print(f"   1. Top Category     : {top_cat}")
print(f"   2. Best Region      : {top_reg}")
print(f"   3. Best Product     : {top_prod}")
print(f"   4. Preferred Payment: {top_pay}")
print(f"   5. Best Month       : {best_month}")
print(f"   6. Top Segment      : {top_seg}")
print(f"   7. Profit Margin    : {profit_margin:.1f}%")
print(f"   8. Avg Order Value  : ₹{avg_order_val:,.0f}")
print("="*55)
print(f"   ✅ ALL CHARTS SAVED in '{os.path.basename(CHARTS_DIR)}' folder (each graph its own PNG)")
print("="*55)
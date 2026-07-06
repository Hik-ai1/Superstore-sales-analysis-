# Global Superstore Sales Analysis
**A profitability deep-dive using pandas, matplotlib, and Python**

## Business Question
Where is this retailer making and losing money, and what should they change to improve profitability without cutting sales?

## Dataset
1,000 orders from a global superstore (2013-2014), covering Sales, Profit, Discount, Category, Sub-Category, Region, and Customer Segment. Source data cleaned for date parsing and profit margin calculated per order.

## Key Findings

### 1. Overall the business is healthy — but unevenly
Total sales of $1.71M generated $289K in profit, an overall margin of **16.9%**. But that average hides big swings underneath.

### 2. Technology is the most profitable category
| Category | Sales | Profit | Margin |
|---|---|---|---|
| Technology | $756,983 | $145,069 | **19.2%** |
| Office Supplies | $352,496 | $61,663 | 17.5% |
| Furniture | $601,492 | $82,189 | 13.7% |

Furniture drives the second-highest sales volume but the lowest margin — it's generating revenue without generating proportional profit.

### 3. Discounting above 20% actively destroys profit
This was the clearest, most actionable finding in the dataset:

| Discount Level | Avg Margin | Orders | Total Profit |
|---|---|---|---|
| 0% | 26.4% | 494 | $261,142 |
| 0-10% | 16.6% | 160 | $57,287 |
| 10-20% | 12.4% | 149 | $20,947 |
| 20-30% | **-10.0%** | 26 | **-$4,880** |
| 30%+ | **-57.3%** | 68 | **-$45,575** |

Orders discounted 30%+ lost money on average — and there were 68 of them, wiping out nearly $46K in profit. This is the single highest-leverage fix available: **capping discounts at 20% would have protected roughly $50K in profit** in this dataset alone, with no change to sales volume assumed.

### 4. A few sub-categories are quietly unprofitable
"Supplies" is the only sub-category with a negative overall margin (-4.4%), despite $2,038 in sales. Small in this dataset, but worth flagging as a category to review pricing or vendor cost on.

### 5. Profitability varies enormously by region
Regions like Western Africa (8.3% margin) and Western Europe (12.6% margin) underperform despite meaningful sales volume, while Canada (24.1%) and Northern Europe (22.7%) run efficiently. This suggests shipping cost, local pricing, or discount practices differ by region and deserve a follow-up analysis.

## Recommendation
1. **Cap discounts at 20%** across all regions and categories — the data shows anything beyond this point loses money more often than not.
2. **Review Furniture pricing or supplier costs** — it's a top-3 revenue category but the weakest margin.
3. **Investigate regional discount policy** in underperforming regions (Western Africa, Western Europe) to see if local discounting practices are driving the margin gap.

## Charts

![Discount vs Profit Margin](charts/chart_discount_margin.png)
![Category Margin](charts/chart_category_margin.png)
![Monthly Trend](charts/chart_monthly_trend.png)
![Region Profit](charts/chart_region_profit.png)

## Tools Used
Python, pandas (cleaning, groupby aggregation, binning), matplotlib (visualization)

## Files
- `analysis.py` — full analysis code
- `charts/` — supporting visuals
- `superstore.csv` — source data

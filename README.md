# Retail Sales Analysis: Product Mix and Revenue Drivers

## Project Overview
In this project, I explored a retail sales dataset in Python to better understand what drives sales and profit across products, categories, regions, and time.

The main goal was not just to look at revenue, but to compare sales with profitability, identify patterns in the product mix, and spot areas that may be underperforming from a business perspective.

## Dataset
This project uses the **Superstore** dataset, which contains order-level retail data such as:

- order dates
- product categories and sub-categories
- sales
- quantity
- discounts
- profit
- customer and regional information

## Tools and Libraries
I completed this project in Python using:

- pandas
- matplotlib
- seaborn

## What I Analyzed
The analysis focuses on:

1. understanding the structure and quality of the dataset  
2. exploring sales and profit distributions  
3. comparing category-level performance  
4. identifying the strongest and weakest sub-categories  
5. taking a closer look at the **Tables** sub-category  
6. analyzing sales trends over time  
7. comparing regional sales and profit performance  
8. examining the relationship between discount levels and profitability  

## Key Findings
Some of the main insights from the analysis were:

- Sales are highly right-skewed, which means most transactions are relatively small, while a small number of orders are very large.
- **Technology** is the strongest overall category, with the highest total sales and total profit.
- **Office Supplies** has the highest quantity sold, but not the highest sales, which suggests a high-volume but lower-value product mix.
- The top 5 sub-categories generate about **56.2% of total sales**, so revenue is fairly concentrated in a limited number of product groups.
- **Tables** stands out as a weak sub-category: it generates relatively high sales, but overall profitability is poor.
- Higher discount levels are clearly associated with lower average profit, and discounts above 20% are unprofitable on average.
- Sales fluctuate over time, but the later years show stronger peaks, especially toward the end of the year.
- The **West** region performs best in both sales and profit, while the **Central** region seems weaker in profit relative to its sales.

## Business Recommendations
Based on the analysis, these would be the main recommendations:

- Reconsider the current discount strategy, especially for discount levels above 20%.
- Investigate the **Tables** sub-category more closely to understand why it performs poorly in terms of profit.
- Focus on protecting and growing the top-performing sub-categories, since they drive a large share of total revenue.
- Evaluate performance using both **sales and profit**, rather than sales alone.
- Take a closer look at regional profitability, especially in the **Central** region.

## Project Structure
- `sales_analysis.py` — main analysis script  
- `findings.txt` — summary of findings and recommendations  
- `README.md` — project overview  

## Possible Next Steps
If I continue working on this project, I would like to:

- save and organize the main charts in the repository
- create a cleaner notebook version of the analysis
- explore customer segments in more detail
- investigate underperforming products further

## Selected Visualizations

### Top 10 Sub-Categories by Sales
![Top 10 Sub-Categories by Sales](images/top10_subcategory_sales.png)

### Bottom 10 Sub-Categories by Profit
![Bottom 10 Sub-Categories by Profit](images/bottom10_subcategory_profit.png)

### Discount vs Profit for Tables
![Discount vs Profit for Tables](images/discount_vs_profit_tables.png)

### Monthly Sales Trend
![Monthly Sales Trend](images/monthly_sales_trend.png)

### Average Profit by Discount Level
![Average Profit by Discount Level](images/avg_profit_by_discount.png)
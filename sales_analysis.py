# Retail Sales Analysis: Product Mix and Revenue Drivers
# This script explores sales, profit, discounts, time trends,
# and regional performance using the Superstore dataset.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df=pd.read_excel("superstore.xls")

df.columns=df.columns.str.lower()
df.columns=df.columns.str.replace(" ", "_").str.replace("/", "_")

sns.set_theme(style="whitegrid")
sns.histplot(data=df, x="sales", bins=30)
plt.title("Distribution of Sales")
plt.xlabel("Sales")
plt.ylabel("Frequency")
#plt.show()

sns.histplot(data=df, x="profit", bins=30)
plt.title("Distribution of Profit")
plt.xlabel("Profit")
plt.ylabel("Frequency")
#plt.show()

category_summary=df.groupby("category").agg({
    "sales": "sum",
    "quantity": "sum",
    "profit": "sum"
})
category_summary=category_summary.sort_values("sales", ascending=False)

#sns.barplot(data=category_summary, x=category_summary.index, y="sales")
plt.title("Total sales by category")
plt.xlabel("Category")
plt.ylabel("Total sales")
#plt.show()

sns.barplot(data=category_summary, x=category_summary.index, y="profit")
plt.title("Total profit by category")
plt.xlabel("Category")
plt.ylabel("Total profit")
#plt.show()

subcategory_sales=df.groupby("sub-category")["sales"].sum().sort_values(ascending=False)
#print(subcategory_sales)

top10_subcategory_sales=subcategory_sales.head(10)
#print("Top 10 sub-categories by sales:")
#print(top10_subcategory_sales)

plt.figure(figsize=(10,6))
sns.barplot(x=top10_subcategory_sales.values, y=top10_subcategory_sales.index,
            color="plum")
plt.title("Top 10 sub-categories by sales",
          fontsize=16,
          fontweight="bold",
          color="purple"
          )
plt.xlabel("Total sales",
           fontsize=12,
           fontweight="bold",
           color="purple"
           )
plt.ylabel("Sub-category",
           fontsize=12,
           fontweight="bold",
           color="purple"
           )
plt.tight_layout()
plt.savefig("images/top10_subcategory_sales.png")
plt.show()

subcategory_profit=df.groupby("sub-category")["profit"].sum().sort_values(ascending=False)
#print(subcategory_profit)

top10_subcategory_profit=subcategory_profit.head(10)
#print("\nTop 10 sub-categories by profit:")
#print(top10_subcategory_profit)

plt.figure(figsize=(10,6))
sns.barplot(x=top10_subcategory_profit.values,
            y=top10_subcategory_profit.index,
            color="plum")
plt.title("Top 10 sub-categories by profit",
          fontsize=16,
          fontweight="bold",
          color="purple")
plt.xlabel("Total profit",
           fontsize=12,
           fontweight="bold",
           color="purple"
           )
plt.ylabel("Sub-category",
           fontsize=12,
           fontweight="bold",
           color="purple"
           )
#plt.show()

bottom10_subcategory_profit = subcategory_profit.tail(10)
#print(bottom10_subcategory_profit)
plt.figure(figsize=(10, 6))
sns.barplot(x=bottom10_subcategory_profit.values,
            y=bottom10_subcategory_profit.index,
            color="plum")
plt.title("Bottom 10 Sub-Categories by Profit",
          fontsize=16,
          fontweight="bold",
          color="purple"
          )
plt.xlabel("Total Profit",
           fontsize=12,
           fontweight="bold",
           color="purple"
           )
plt.ylabel("Sub-Category",
           fontsize=12,
           fontweight="bold",
           color="purple"
           )
plt.tight_layout()
plt.savefig("images/bottom10_subcategory_profit.png")
plt.show()

tables_df=df[df["sub-category"]=="Tables"]
#print(tables_df[["sales", "quantity", "discount", "profit"]].describe())

plt.figure(figsize=(8,5))
sns.scatterplot(data=tables_df, x="discount", y="profit", color="plum")
plt.title("Discount vs Profit for Tables",
          fontsize=16,
          fontweight="bold",
          color="purple"
          )
plt.xlabel("Discount",
           fontsize=12,
           fontweight="bold",
           color="purple"
           )
plt.ylabel("Profit",
           fontsize=12,
           fontweight="bold",
           color="purple"
           )
plt.tight_layout()
plt.savefig("images/discount_vs_profit_tables.png")
plt.show()

top5_sales_share=subcategory_sales.head(5).sum()/subcategory_sales.sum() *100
#print(top5_sales_share)

df["year_month"]=df["order_date"].dt.to_period("M")
#print(df[["order_date", "year_month"]].head())

monthly_sales=df.groupby("year_month")["sales"].sum()
#print(monthly_sales)

plt.figure(figsize=(12,6))
sns.lineplot(x=monthly_sales.index.astype(str),
             y=monthly_sales.values,
             color="plum")
plt.title("Monthly sales trend",
          fontsize=16,
          fontweight="bold",
          color="purple"
          )
plt.xlabel("Year-Month",
           fontsize=12,
           fontweight="bold",
           color="purple"
           )
plt.ylabel("Total sales",
           fontsize=12,
           fontweight="bold",
           color="purple"
           )
plt.xticks(ticks=range(0, len(monthly_sales.index),3),
           labels=monthly_sales.index.astype(str)[::3],
           rotation=45)
plt.tight_layout()
plt.savefig("images/monthly_sales_trend.png")
plt.show()

df["year"]=df["order_date"].dt.year
yearly_sales=df.groupby("year")["sales"].sum()
#print(yearly_sales)

plt.figure(figsize=(8, 5))
sns.barplot(x=yearly_sales.index, y=yearly_sales.values)
plt.title("Total Sales by Year")
plt.xlabel("Year")
plt.ylabel("Total Sales")
#plt.show()

region_sales=df.groupby("region")["sales"].sum().sort_values(ascending=False)
#print(region_sales)

plt.figure(figsize=(8, 5))
sns.barplot(x=region_sales.index, y=region_sales.values)
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
#plt.show()

region_profit = df.groupby("region")["profit"].sum().sort_values(ascending=False)
#print(region_profit)

plt.figure(figsize=(8, 5))
sns.barplot(x=region_profit.index, y=region_profit.values)
plt.title("Total Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
#plt.show()

#print(df["discount"].value_counts().sort_index())

discount_profit=df.groupby("discount")["profit"].mean()
#print(discount_profit)

plt.figure(figsize=(10,6))
sns.barplot(x=discount_profit.index,
            y=discount_profit.values,
            color="plum")
plt.title("Average profit by discount level",
          fontsize=16,
          fontweight="bold",
          color="purple"
          )
plt.xlabel("Discount",
           fontsize=12,
           fontweight="bold",
           color="purple"
           )
plt.ylabel("Average profit",
           fontsize=12,
           fontweight="bold",
           color="purple"
           )
plt.axhline(0, color="black", linestyle="--")
plt.tight_layout()
plt.savefig("images/avg_profit_by_discount.png")
plt.show()
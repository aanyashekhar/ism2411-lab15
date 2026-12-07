#self assesment questions
#question 1:



import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("data/clean_sales.csv",parse_dates=["order_date"])

#exercise 1
print(df.groupby("region")["revenue"].sum().reset_index())

df["month"]=df["order_date"].dt.month

print(df.info())

plt.figure(figsize=(10,5))
by_region=(df.groupby("region")["revenue"].sum()
            .reset_index().sort_values("revenue",ascending=False))
plt.bar(by_region["region"],by_region["revenue"],color="#fb8b24")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png",dpi=150)
plt.show()
# south

#excercise 2
df["month"]=df["order_date"].dt.month
by_month=df.groupby("month")["revenue"].sum().reset_index()
print(by_month)

plt.figure(figsize=(10,5))
plt.plot(by_month["month"],by_month["revenue"],marker="o",color="#fb8b24")
plt.xticks(range(1,13))
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png",dpi=150)
plt.show()

peak=by_month.loc[by_month["revenue"].idxmax()]
avg_month=by_month["revenue"].mean()
pct_above=(peak["revenue"]/avg_month-1)*100
print(f"Q2: Month {int(peak['month'])} is the peak at ${peak['revenue']:,.2f}, {pct_above:.1f}% above the monthly average of ${avg_month:,.2f}.")
#december is the peak month with 195214, 30.3% above monthly average

#exercise 3
plt.figure(figsize=(10,5))
plt.hist(df["revenue"],bins=20,color="#fb8b24",edgecolor="white")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png",dpi=150)
plt.show()

median_order=df["revenue"].median()
mean_order=df["revenue"].mean()
print(f"Q3: median order = ${median_order:,.2f}, mean order = ${mean_order:,.2f}")
#right-skewed, use the median 

#exercise 4
#which product cateogory brings in the most revenue
by_category=(df.groupby("product_category")["revenue"].sum()
              .reset_index().sort_values("revenue",ascending=False))
print(by_category)

plt.figure(figsize=(10,5))
plt.bar(by_category["product_category"],by_category["revenue"],color="#fb8b24")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_custom.png",dpi=150)
plt.show()

top_cat=by_category.iloc[0]
print(f"Q4: {top_cat['product_category']} is the top category with ${top_cat['revenue']:,.2f} in revenue.")
#

#exercise 5
plt.figure(figsize=(10,5))
sns.histplot(data=df,x="revenue",bins=20,color="#fb8b24")
plt.title("Distribution of Order Size (Seaborn)")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution_seaborn.png",dpi=150)
plt.show()

#exercise 6
by_region=df.groupby("region").agg({"revenue":"sum","order_id":"count"}).reset_index()
by_region["aov"]=by_region["revenue"]/by_region["order_id"]
print(by_region.sort_values("aov",ascending=False))

by_region=(df.groupby("region")["revenue"].sum()
            .reset_index().sort_values("revenue",ascending=False))


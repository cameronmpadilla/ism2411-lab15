#1- I think that if someone new was to look at the datasets they could get a good idea of what each one represents. The only thing I would change would be the month labels on graph q2. Currently, the months just show as number 0 through 12. I would want to change the months to names so that it is easier to understand.
#2- Q1: Region South drove $607436.30 in revenue, which is 11.98% above average. Q2: December had the highest revenue at almost $200,000 which is % above average. Q3: At a revenue of 0 the frequency was around 3,500. Q4: The product that has the most revenue is electronics, at a revenue of over $600,000.
#3-

# Exercise 1: Revenue by Region

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])
revenue_by_region = (df.groupby("region")["revenue"].sum().reset_index().sort_values("revenue", ascending=False))

plt.figure(figsize=(8, 5))
plt.bar(revenue_by_region['region'], revenue_by_region['revenue'], color='#fabf24')
plt.title('Total Revenue by Region')
plt.ylabel('Revenue ($)')
plt.xlabel('Region')
plt.tight_layout()
plt.savefig('q1_revenue_by_region.png')
plt.show()

print(df.groupby("region")["revenue"].sum().reset_index())


#Top region is South, dollar amount is 607436.30

# Exercise 2: Monthly Revenue Trend

df['month_name'] = df['order_date'].dt.month_name()
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
df["revenue"] = df["unit_price"] * df["quantity_sold"]

print(df['month'].unique())

by_region = df.groupby('region').agg({'revenue': 'sum', 'order_id': 'count'}).reset_index()
by_region['aov'] = by_region['revenue'] / by_region['order_id']

print(by_region.sort_values(by='aov', ascending=False))

monthly = df.groupby('month')['revenue'].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly['month'], monthly['revenue'], marker='o', color='#60a5fa')
plt.bar(monthly['month'], monthly['revenue'], color='#fabf24')
plt.title('Total Revenue by Month')
plt.ylabel('Revenue ($)')
plt.xlabel('Month')
plt.tight_layout()
plt.savefig('q2_monthly_trend.png')
plt.show()

# The peak month was December and it was 11.98 percent above average. 

# Exercise 3: Order Size Distribution

mean_order = df["revenue"].mean()
median_order = df['revenue'].median()

plt.figure(figsize=(8, 5))

sns.histplot(data=df, x="revenue", bins=20, color="steelblue")

plt.title("Order Size Distribution")
plt.xlabel("Revenue")
plt.ylabel("Frequency")

plt.savefig("charts/q3_order_distribution.png")
plt.show()

# plt.figure(figsize = (8, 5))
# plt.hist(df['revenue'], bins = 20, color = 'steelblue', edgecolor = 'black')
# plt.title('Order Size Distribution')
# plt.xlabel('Revenue ($)')
# plt.ylabel('Frequency')
# plt.tight_layout()
# plt.savefig('order_size_distribution.png')
# plt.show()

# The distribution of this graph is right skewed, so a business analyst should use the median.

# Exercise 4: Your own business question

product_category = (df.groupby('product_category')['revenue'].sum().reset_index().sort_values('revenue', ascending=False))


plt.figure(figsize=(8, 5))
plt.bar(product_category['product_category'], product_category['revenue'], color='#fabf24')
plt.title('Total Revenue by Product Category')
plt.ylabel('Revenue ($)')
plt.xlabel('Product Category')
plt.tight_layout()
plt.savefig('q4_custom.png')
plt.show()

# My question is which product generates the most revenue? The chart I chose is a bar chart because the products are split into categories. 

# Exercise 5: Seaborn Version

# Asthetically the seaborn histogram looks more appealing and clearer to understand as opposed to the standard matplotlib histogram.

# Exercise 6: Multiple aggregations

region_summary = (df.groupby("region").agg(total_revenue=("revenue", "sum"),order_count=("order_id", "count")).reset_index())

print(region_summary)

region_summary["avg_order_value"] = (region_summary["total_revenue"] / region_summary["order_count"])

print(region_summary)

# The South region has the most orders, and the North region has the highest average order value.


import csv

sales = []

with open('sales_data.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        row['quantity'] = int(row['quantity'])
        row['price'] = float(row['price'])
        sales.append(row)
print(f"Total sales records: {len(sales)}") 

quantity = []
for sale in sales:
    quantity.append(sale['quantity'])
print(f"Total quantity sold: {sum(quantity)}")

price = []
for sale in sales:
    price.append(sale['price'])
print(f"Average price: {sum(price) / len(price):.2f}")

revenue = []
for sale in sales:
    revenue.append(sale['quantity'] * sale['price'])
print(f"Total revenue: ${sum(revenue):.2f}")

per_product_revenue = {}
for sale in sales:
    product = sale['product']
    revenue = sale['quantity'] * sale['price']
    if product in per_product_revenue:
        per_product_revenue[product] += revenue
    else:
        per_product_revenue[product] = revenue
print("Revenue per product:")
for product, revenue in per_product_revenue.items():
    print(f"{product}: ${revenue:.2f}")

date_revenue = {}
for sale in sales:
    date = sale['date']
    revenue = sale['quantity'] * sale['price']
    if date in date_revenue:
        date_revenue[date] += revenue
    else:
        date_revenue[date] = revenue
print("Revenue per date:")
for date, revenue in date_revenue.items():
    print(f"{date}: ${revenue:.2f}")


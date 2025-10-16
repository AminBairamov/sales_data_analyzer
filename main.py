import csv
from collections import defaultdict

def analyze_sales(filename):
    total_revenue = 0
    total_items = 0
    category_revenue = defaultdict(float)
    product_sales = defaultdict(int)

    with open(filename, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            price = float(row['Price'])
            quantity = int(row['Quantity'])
            category = row['Category']
            product = row['Product']

            total_revenue += price * quantity
            total_items += quantity
            category_revenue[category] += price * quantity
            product_sales[product] += quantity

    avg_price = total_revenue / total_items
    top_product = max(product_sales, key=product_sales.get)
    top_category = max(category_revenue, key=category_revenue.get)

    print("SALES REPORT")
    print(f"Total revenue: ${total_revenue:.2f}")
    print(f"Average item price: ${avg_price:.2f}")
    print(f"Top-selling product: {top_product}")
    print(f"Most profitable category: {top_category}")

if __name__ == "__main__":
    analyze_sales("sales_data.csv")

"""
REFLECTION

1. In real work, I would use bracket notation for required info like a hospital account ID or order amount becuase if that is missing, something is broken and the program should stop right away. I would use '.get()' for optional details , like a secondary contact number or account tier, where a blank spot is totally normal and can just use a default value instead. My rule of thumb is, use brackets when missing data is a real error, and use '.get()' when missing data is just normal day-to-day stuff. 
2. Building a summary dictionary by looping and adding up totals reminds me of using a PivotTable or 'SUMIFS' in Excel. Since I want to go into medical sales, using Python for this would be way more helpful than Excel when tracking thounsands of product orders across different hospital territories. Excel can get super slow and laggy with massive spreadsheets, whereas a Python script runs in seconds and automatically updates the territory totals without me having to manually drag formulas or risk copy and paste mistakes.
"""
# Exercise 1: One customer 
customer = {
    "name": "Moe",
    "email": "more@example.com",
    "tier": "gold",
    "ytd_spend": 1250.50
}

print(customer["name"])
print(customer["email"])
print(customer["tier"])
print(customer["ytd_spend"])
print(customer)

# Exercise 2: Update and add
customer["phone"] = "555-0199"
print(customer)
customer["tier"] = "platinum"
print(customer)

del customer["email"]
print(customer)

# Exercise 3: Safe lookup 
print(customer.get("email", "no email on file"))

try:
    print(customer["email"])
except KeyError:
    print("KeyError: 'email' not found")

# Exercise 4: Iterate 
for key, value in customer.items():
    print(f"{key}: {value}")

# Without .items(), looping over 'for x in customer:' only iterates 
# thorugh the dictionary's keys isntead of both keys and values. 

# Exercise 5: Lookup table 
tier_discounts = {
    "bronze": 0,
    "silver": 0.05,
    "gold": 0.10,
    "platinum": 0.15
}

purchase_amount = 200
discount_rate = tier_discounts.get(customer["tier"], 0)
final_price = purchase_amount * (1-discount_rate)

print(f"Tier: {customer['tier']}, Discount: {discount_rate:.0%}, Final Price: ${final_price:.2f}")

# Exercise 6: List of dicts 
customers = [
    {"name": "Moe", "email": "moe@example.com", "tier": "platinum", "ytd_spend": 1250.50},
    {"name": "Sara", "email": "sara@example.com", "tier": "silver", "ytd_spend": 420.00},
    {"name": "Liam", "email": "liam@example.com", "tier": "gold", "ytd_spend": 890.00}
]

order_total = 300
for cust in customers: 
    rate = tier_discounts.get(cust["tier"], 0)
    discount_amount = order_total * rate
    print(f"{cust['name']} ([{cust['tier']}): ${discount_amount:.2f} discount")

# Exercise 7: Nested catalog
catalog = {
    "Widget A": {"price": 9.99, "stock": 150},
    "Gadget C": {"price": 49.99, "stock": 8}, 
    "Tool B": {"price": 19.50, "stock": 25}
}

for product_name, details in catalog.items():
    if details["stock"] < 20:
        print(f"LOW STOCK: {product_name} (only {details['stock']} left)")

# Exercise 8: Sales by region 
transactions = [
    {"region": "South", "amount": 300},
    {"region": "North", "amount": 150},
    {"region": "South", "amount": 200},
    {"region": "West", "amount": 400}
]

regional_sales = {}
for tx in transactions: 
    region = tx["region"]
    amount = tx["amount"]
    regional_sales[region] = regional_sales.get(region, 0) + amount

for region in sorted(regional_sales):
    print(f"{region}: {regional_sales[region]}")
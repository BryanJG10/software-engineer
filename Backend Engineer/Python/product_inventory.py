# Product information
product_id = "PROD-1001"
product_name = "Wireless Headphones"
product_category = "Electronics"
unit_price = 89.99
available_quantity = 150
customer_rating = 4.8
in_stock = True
discontinued = False
restock_date = None

print("\n===== PRODUCT INVENTORY =====\n")
print(f"Product ID: {product_id}")
print(f"Product Name: {product_name}")
print(f"Category: {product_category}")
print(f"Unit Price: ${unit_price}:.2f")
print(f"Available Quantity: {available_quantity}")
print(f"Customer Rating: {customer_rating}")
print(f"In Stock: {in_stock}")
print(f"Discontinued: {discontinued}")
print(f"Restock Data: {restock_date}")

print("\n===== DATA TYPES =====\n")
print(f"Product ID: {type(product_id)}")
print(f"Product Name: {type(product_name)}")
print(f"Category: {type(product_category)}")
print(f"Unit Price: {type(unit_price)}")
print(f"Available Quantity: {type(available_quantity)}")
print(f"Customer Rating: {type(customer_rating)}")
print(f"In Stock: {type(in_stock)}")
print(f"Discontinued: {type(discontinued)}")
print(f"Restock Date: {type(restock_date)}")
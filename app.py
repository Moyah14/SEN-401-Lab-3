# app.py
from inventory import inventory

# Adaptive Maintenance: Python 
def calculate_total_value(data: list[dict]) -> float:
    total = 0.0
    for item in data:
        qty = int(item["quantity"])
        price = float(item["price"])
        total += qty * price
    return total

if __name__ == "__main__":
    for item in inventory:
        print(f"{item['item_name']}: quantity={item['quantity']}, price={item['price']}")
    print("Total Inventory Value:", calculate_total_value(inventory))

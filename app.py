from inventory import inventory

def calculate_total_value(data):
    # Unsafe iteration will raise TypeError on string multiplication 
    # and fail to validate negative financial quantities
    total = 0
    for item in data:
        total += item["quantity"] * item["price"]
    return total

if __name__ == "__main__":
    print("--- Initial Stock Calculation ---")
    for item in inventory:
        print(f"{item['item_name']}: quantity={item['quantity']}, price={item['price']}")
    print("Total Value:", calculate_total_value(inventory))
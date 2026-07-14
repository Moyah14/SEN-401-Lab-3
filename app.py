# app.py
from inventory import inventory
from utils.helpers import highest_stock_item, lowest_stock_item

def calculate_total_value(data: list[dict]) -> float:
    return sum(int(item["quantity"]) * float(item["price"]) for item in data)

def calculate_average_price(data: list[dict]) -> float:
    if not data:
        return 0.0
    return sum(float(item["price"]) for item in data) / len(data)

if __name__ == "__main__":
    print("=" * 55)
    print(f"{'ITEM NAME':<15} | {'QTY':<8} | {'UNIT PRICE ($)':<14} | {'VAL ($)':<10}")
    print("=" * 55)
    for item in inventory:
        val = int(item["quantity"]) * float(item["price"])
        print(f"{item['item_name']:<15} | {item['quantity']:<8} | {item['price']:<14.2f} | {val:<10.2f}")
    print("=" * 55)
    print(f"Total Portfolio Value:  ${calculate_total_value(inventory):.2f}")
    print(f"Average Unit Price:     ${calculate_average_price(inventory):.2f}")

    # Display refactored helpers data output
    hi = highest_stock_item(inventory)
    lo = lowest_stock_item(inventory)
    if hi and lo:
        print(f"Highest Stock Item:     {hi['item_name']} ({hi['quantity']} units)")
        print(f"Lowest Stock Item:      {lo['item_name']} ({lo['quantity']} units)")
    print("=" * 55)

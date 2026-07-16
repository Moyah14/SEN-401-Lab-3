"""
Module: app.py
Purpose: Lab 4 entry point — migrates Lab 3 data to SQLite and prints stock reports.
"""

from __future__ import annotations

from controllers import (
    calculate_average_price,
    calculate_total_value,
    format_inventory_table,
)
from models import fetch_all_items, migrate_from_inventory_module
from utils import highest_stock_item, lowest_stock_item


def main() -> None:
    """Migrate seed data, load inventory from SQLite, and print the report."""
    migrate_from_inventory_module()
    items = fetch_all_items()

    for line in format_inventory_table(items):
        print(line)

    print(f"Total Portfolio Value:  ${calculate_total_value(items):.2f}")
    print(f"Average Unit Price:     ${calculate_average_price(items):.2f}")

    hi = highest_stock_item(items)
    lo = lowest_stock_item(items)
    if hi and lo:
        print(f"Highest Stock Item:     {hi['item_name']} ({hi['quantity']} units)")
        print(f"Lowest Stock Item:      {lo['item_name']} ({lo['quantity']} units)")
    print("=" * 55)


if __name__ == "__main__":
    main()

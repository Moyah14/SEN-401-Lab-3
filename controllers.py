"""
Module: controllers.py
Purpose: Business-logic controllers for inventory calculations and reporting.
"""

from __future__ import annotations


def calculate_total_value(data: list[dict]) -> float:
    """Return total portfolio value (quantity × unit price for all items)."""
    return sum(int(item["quantity"]) * float(item["price"]) for item in data)


def calculate_average_price(data: list[dict]) -> float:
    """Return the average unit price across inventory items."""
    if not data:
        return 0.0
    return sum(float(item["price"]) for item in data) / len(data)


def item_line_value(item: dict) -> float:
    """Return the stock value for a single inventory item."""
    return int(item["quantity"]) * float(item["price"])


def format_inventory_table(data: list[dict]) -> list[str]:
    """Build aligned console table lines for inventory rows."""
    lines: list[str] = [
        "=" * 55,
        f"{'ITEM NAME':<15} | {'QTY':<8} | {'UNIT PRICE ($)':<14} | {'VAL ($)':<10}",
        "=" * 55,
    ]
    for item in data:
        val = item_line_value(item)
        lines.append(
            f"{item['item_name']:<15} | {item['quantity']:<8} | "
            f"{item['price']:<14.2f} | {val:<10.2f}"
        )
    lines.append("=" * 55)
    return lines

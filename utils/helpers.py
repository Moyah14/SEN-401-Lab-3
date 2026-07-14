# utils/helpers.py
"""
Module: helpers.py
Purpose: Implements inventory metadata helpers using the standard library.
"""

def highest_stock_item(data: list[dict]) -> dict | None:
    """Identifies the inventory item holding the maximum physical quantity."""
    if not data:
        return None
    return max(data, key=lambda x: int(x["quantity"]))

def lowest_stock_item(data: list[dict]) -> dict | None:
    """Identifies the inventory item holding the minimum physical quantity."""
    if not data:
        return None
    return min(data, key=lambda x: int(x["quantity"]))

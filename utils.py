"""
Module: utils.py
Purpose: Inventory metadata helpers (re-engineered from Lab 3 utils/helpers.py).
"""

from __future__ import annotations


def highest_stock_item(data: list[dict]) -> dict | None:
    """Identify the inventory item holding the maximum physical quantity."""
    if not data:
        return None
    return max(data, key=lambda x: int(x["quantity"]))


def lowest_stock_item(data: list[dict]) -> dict | None:
    """Identify the inventory item holding the minimum physical quantity."""
    if not data:
        return None
    return min(data, key=lambda x: int(x["quantity"]))

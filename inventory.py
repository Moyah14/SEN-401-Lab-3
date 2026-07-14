# Baseline inventory containing intentional bugs for Corrective Maintenance simulation

inventory = [
    {"item_name": "Laptop", "quantity": 10, "price": 1200.50},
    {"item_name": "Mouse", "quantity": 50, "price": 25.00},
    {"item_name": "Keyboard", "quantity": 30, "price": 75.00},  # FIXED: Changed string "30" to integer 30
    {"item_name": "Monitor", "quantity": 15, "price": 350.00}   # FIXED: Sanitized invalid negative price to 350.00
]
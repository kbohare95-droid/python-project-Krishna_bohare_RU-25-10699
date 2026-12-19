"""
Name: Krishna Bohare
Roll Number: RU-25-10699
Unit: Unit 2 - Python Collections, Modules & Functions
Question Number: 2.1 - Modular Retail Inventory & Billing System (Main Driver)
"""

import os
import sys

# Ensure sibling helper module billing_utils.py is importable from any working directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import billing_utils as bu


def main() -> None:
    inventory = bu.get_initial_inventory()
    cart = []

    print("=" * 70)
    print("        UNIT 2.1: MODULAR RETAIL INVENTORY & BILLING SYSTEM")
    print("=" * 70)
    bu.display_inventory(inventory)

    while True:
        code = input("Enter product code to add (or 'DONE' to checkout): ").strip().upper()
        if code == "DONE":
            break
        if code not in inventory:
            print("  [!] Product code not found. Try again.")
            continue

        product = inventory[code]
        try:
            qty = int(input(f"Enter quantity for {product['name']} (Available: {product['stock']}): ").strip())
            if qty <= 0:
                print("  [!] Quantity must be greater than zero.")
                continue
            if qty > product["stock"]:
                print(f"  [!] Insufficient stock. Only {product['stock']} unit(s) left.")
                continue
        except ValueError:
            print("  [!] Invalid quantity. Enter a whole number.")
            continue

        product["stock"] -= qty
        cart.append({
            "code": code,
            "name": product["name"],
            "qty": qty,
            "unit_price": product["price"],
        })
        print(f"  [+] Added {qty} × {product['name']} to cart.")

    if not cart:
        print("\nCart is empty. No invoice generated.")
        return

    bu.generate_invoice(cart, inventory)
    print("\nUpdated Remaining Inventory:")
    bu.display_inventory(inventory)


if __name__ == "__main__":
    main()

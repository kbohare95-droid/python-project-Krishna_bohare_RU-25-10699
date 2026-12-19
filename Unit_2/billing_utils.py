"""
Name: Krishna Bohare
Roll Number: RU-25-10699
Unit: Unit 2 - Python Collections, Modules & Functions
Question Number: 2.1 - Custom Helper Module for Retail Inventory & Billing System
"""

import math
from datetime import datetime

GST_RATE = 0.18
PROMO_CATEGORIES = {"Electronics", "Accessories"}


def get_initial_inventory() -> dict:
    """Return sample store inventory stored as nested dictionaries."""
    return {
        "P101": {"name": "Wireless Mouse", "price": 799.0, "stock": 15, "category": "Accessories"},
        "P102": {"name": "Mechanical Keyboard", "price": 2499.0, "stock": 10, "category": "Electronics"},
        "P103": {"name": "USB-C Hub", "price": 1299.0, "stock": 12, "category": "Accessories"},
        "P104": {"name": "Notebook Pack", "price": 250.0, "stock": 40, "category": "Stationery"},
        "P105": {"name": "LED Desk Lamp", "price": 1150.0, "stock": 8, "category": "Home"},
    }


def display_inventory(inventory: dict) -> None:
    """Display available products in a formatted table."""
    print("\n" + "-" * 70)
    print(f"{'Code':<8}{'Product Name':<24}{'Category':<14}{'Price (INR)':>12}{'Stock':>10}")
    print("-" * 70)
    for code, details in inventory.items():
        print(
            f"{code:<8}{details['name']:<24}{details['category']:<14}"
            f"{details['price']:>12.2f}{details['stock']:>10}"
        )
    print("-" * 70)


def calculate_discount_rate(subtotal: float) -> float:
    """Return tiered discount rate based on pre-tax subtotal."""
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def analyze_categories(cart: list, inventory: dict) -> dict:
    """Use set operations to inspect purchased categories vs promotional categories."""
    purchased_categories = {inventory[item["code"]]["category"] for item in cart}
    matched_promos = purchased_categories & PROMO_CATEGORIES
    non_promo = purchased_categories - PROMO_CATEGORIES
    unclaimed_promos = PROMO_CATEGORIES - purchased_categories
    return {
        "purchased": purchased_categories,
        "matched_promos": matched_promos,
        "non_promo": non_promo,
        "unclaimed_promos": unclaimed_promos,
    }


def generate_invoice(cart: list, inventory: dict) -> None:
    """Calculate tiered discounts, GST, and print a timestamped invoice."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    subtotal = sum(item["qty"] * item["unit_price"] for item in cart)
    discount_rate = calculate_discount_rate(subtotal)
    discount_amt = subtotal * discount_rate
    taxable_amt = subtotal - discount_amt
    gst_amt = taxable_amt * GST_RATE
    grand_total = math.ceil(taxable_amt + gst_amt)

    cat_report = analyze_categories(cart, inventory)

    print("\n" + "=" * 68)
    print("                     RETAIL TAX INVOICE")
    print("=" * 68)
    print(f"Timestamp : {timestamp}")
    print("-" * 68)
    print(f"{'Code':<8}{'Item':<24}{'Qty':>6}{'Rate':>14}{'Amount':>16}")
    print("-" * 68)
    for item in cart:
        line_total = item["qty"] * item["unit_price"]
        print(
            f"{item['code']:<8}{item['name']:<24}{item['qty']:>6}"
            f"{item['unit_price']:>14.2f}{line_total:>16.2f}"
        )
    print("-" * 68)
    print(f"{'Subtotal':<52}{subtotal:>16.2f}")
    print(f"{f'Tiered Discount ({int(discount_rate * 100)}%)':<52}{-discount_amt:>16.2f}")
    print(f"{'Taxable Amount':<52}{taxable_amt:>16.2f}")
    print(f"{'GST (18%)':<52}{gst_amt:>16.2f}")
    print(f"{'Grand Total (Rounded Up)':<52}{grand_total:>16.2f}")
    print("=" * 68)
    print("Category Set Analysis:")
    print(f"  Purchased Categories : {sorted(cat_report['purchased'])}")
    print(f"  Promo Matches (&)    : {sorted(cat_report['matched_promos'])}")
    print(f"  Non-Promo Items (-)  : {sorted(cat_report['non_promo'])}")
    print(f"  Unclaimed Promos (-) : {sorted(cat_report['unclaimed_promos'])}")
    print("=" * 68)

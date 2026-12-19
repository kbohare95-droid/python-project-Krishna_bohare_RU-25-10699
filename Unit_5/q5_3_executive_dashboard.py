"""
Name: Krishna Bohare
Roll Number: RU-25-10699
Unit: Unit 5 - Data Manipulation & Visualization using Pandas & Matplotlib
Question Number: 5.3 - Executive Business Analytics Dashboard
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DASHBOARD_PATH = os.path.join(BASE_DIR, "dashboard.png")


def build_datasets() -> tuple:
    """Create 12-month financial dataset, category totals, and order-value distribution."""
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    revenue = [420, 460, 510, 495, 560, 610, 640, 625, 690, 740, 810, 890]
    expenses = [310, 325, 345, 340, 370, 395, 410, 405, 430, 455, 490, 520]
    ad_spend = [35, 42, 48, 45, 55, 62, 66, 60, 72, 78, 88, 96]

    monthly_df = pd.DataFrame({
        "Month": months,
        "Revenue": revenue,
        "Expenses": expenses,
        "Ad_Spend": ad_spend,
    })
    monthly_df["Profit"] = monthly_df["Revenue"] - monthly_df["Expenses"]

    categories = ["Electronics", "Accessories", "Furniture", "Software", "Services"]
    category_sales = [2450, 1380, 1120, 1640, 860]

    rng = np.random.default_rng(42)
    order_values = rng.normal(loc=4800, scale=1400, size=250).clip(800, 10000)

    return monthly_df, categories, category_sales, order_values


def generate_dashboard() -> None:
    monthly_df, categories, category_sales, order_values = build_datasets()

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": "#CBD5E1",
        "axes.linewidth": 0.9,
    })

    fig, axes = plt.subplots(2, 2, figsize=(14, 9.5), dpi=200)
    fig.patch.set_facecolor("#F8FAFC")

    # 1. Line Plot: Monthly Revenue vs. Expenses
    ax1 = axes[0, 0]
    ax1.set_facecolor("#FFFFFF")
    ax1.plot(monthly_df["Month"], monthly_df["Revenue"], marker="o", linewidth=2.4,
             color="#1D4ED8", label="Revenue (INR '000)")
    ax1.plot(monthly_df["Month"], monthly_df["Expenses"], marker="s", linewidth=2.2,
             linestyle="--", color="#DC2626", label="Expenses (INR '000)")
    ax1.fill_between(monthly_df["Month"], monthly_df["Expenses"], monthly_df["Revenue"],
                     color="#DBEAFE", alpha=0.45, label="Net Profit Margin")
    ax1.set_title("Monthly Revenue vs. Expenses", fontsize=12, fontweight="bold", color="#0F172A", pad=10)
    ax1.set_xlabel("Month", fontsize=10)
    ax1.set_ylabel("Amount (INR Thousands)", fontsize=10)
    ax1.grid(True, linestyle=":", alpha=0.6)
    ax1.legend(loc="upper left", frameon=True, fontsize=9)

    # 2. Scatter Plot: Ad Spend vs. Profit
    ax2 = axes[0, 1]
    ax2.set_facecolor("#FFFFFF")
    scatter = ax2.scatter(
        monthly_df["Ad_Spend"], monthly_df["Profit"],
        c=monthly_df["Revenue"], cmap="viridis", s=110, edgecolors="#0F172A", linewidths=0.7,
        label="Monthly Observation"
    )
    slope, intercept = np.polyfit(monthly_df["Ad_Spend"], monthly_df["Profit"], 1)
    x_line = np.linspace(monthly_df["Ad_Spend"].min(), monthly_df["Ad_Spend"].max(), 50)
    ax2.plot(x_line, slope * x_line + intercept, color="#EA580C", linewidth=1.8,
             linestyle="-.", label="Trend Line")
    ax2.set_title("Advertising Spend vs. Net Profit", fontsize=12, fontweight="bold", color="#0F172A", pad=10)
    ax2.set_xlabel("Ad Spend (INR Thousands)", fontsize=10)
    ax2.set_ylabel("Net Profit (INR Thousands)", fontsize=10)
    ax2.grid(True, linestyle=":", alpha=0.6)
    ax2.legend(loc="upper left", frameon=True, fontsize=9)
    cbar = fig.colorbar(scatter, ax=ax2, pad=0.02)
    cbar.set_label("Revenue (INR '000)", fontsize=8.5)

    # 3. Bar Chart: Category-Wise Sales
    ax3 = axes[1, 0]
    ax3.set_facecolor("#FFFFFF")
    bar_colors = ["#1D4ED8", "#0EA5E9", "#10B981", "#8B5CF6", "#F59E0B"]
    bars = ax3.bar(categories, category_sales, color=bar_colors, edgecolor="#1E293B", linewidth=0.6, width=0.58)
    for bar in bars:
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width() / 2, height + 55, f"{height:,}",
                 ha="center", va="bottom", fontsize=9, fontweight="bold", color="#1E293B")
    ax3.set_ylim(0, max(category_sales) * 1.16)
    ax3.set_title("Annual Sales by Product Category", fontsize=12, fontweight="bold", color="#0F172A", pad=10)
    ax3.set_xlabel("Category", fontsize=10)
    ax3.set_ylabel("Total Sales (INR Thousands)", fontsize=10)
    ax3.grid(axis="y", linestyle=":", alpha=0.6)

    # 4. Histogram: Order-Value Distribution
    ax4 = axes[1, 1]
    ax4.set_facecolor("#FFFFFF")
    ax4.hist(order_values, bins=16, color="#0D9488", alpha=0.82, edgecolor="#0F172A", linewidth=0.7)
    mean_val = float(np.mean(order_values))
    ax4.axvline(mean_val, color="#DC2626", linestyle="--", linewidth=2.0,
                label=f"Mean Order: INR {mean_val:,.0f}")
    ax4.set_title("Order-Value Distribution (n = 250 Orders)", fontsize=12, fontweight="bold", color="#0F172A", pad=10)
    ax4.set_xlabel("Order Value (INR)", fontsize=10)
    ax4.set_ylabel("Frequency", fontsize=10)
    ax4.grid(axis="y", linestyle=":", alpha=0.6)
    ax4.legend(loc="upper right", frameon=True, fontsize=9)

    fig.suptitle(
        "Executive Business Analytics Dashboard (FY 2026)",
        fontsize=16, fontweight="bold", color="#0F172A", y=0.98
    )
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(DASHBOARD_PATH, dpi=200)
    plt.close(fig)
    print(f"Dashboard successfully generated and saved to: {DASHBOARD_PATH}")


def main() -> None:
    generate_dashboard()


if __name__ == "__main__":
    main()

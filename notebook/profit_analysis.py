import pandas as pd
import numpy as np

pd.set_option("display.float_format", lambda x: f"{x:,.2f}")


FILE = "Areca_Plate_Raw_Dataset.xlsx"

sales = pd.read_excel(FILE, sheet_name="sales_data")
expenses = pd.read_excel(FILE, sheet_name="expenses_data")
investment = pd.read_excel(FILE, sheet_name="investment_data")
plate_master = pd.read_excel(FILE, sheet_name="plate_master")

print("Sales data shape:", sales.shape)
print("Expenses data shape:", expenses.shape)
print(sales.head())


monthly_revenue = (
    sales.groupby(["month", "channel"])["revenue"]
    .sum()
    .reset_index()
    .rename(columns={"revenue": "total_revenue"})
)

print("\nMonthly revenue by channel:")
print(monthly_revenue.head(9))



monthly_expenses = (
    expenses.groupby("month")["amount"]
    .sum()
    .reset_index()
    .rename(columns={"amount": "total_expenses"})
)

print("\nMonthly total expenses:")
print(monthly_expenses.head())



profit_df = monthly_revenue.merge(monthly_expenses, on="month")
profit_df["net_profit"] = profit_df["total_revenue"] - profit_df["total_expenses"]
profit_df["profit_margin_pct"] = (
    profit_df["net_profit"] / profit_df["total_revenue"] * 100
).round(2)

print("\nProfit by channel and month:")
print(profit_df.head(9))


avg_profit_by_channel = (
    profit_df.groupby("channel")[["total_revenue", "total_expenses", "net_profit", "profit_margin_pct"]]
    .mean()
    .round(2)
    .sort_values("net_profit")
)

print("\n" + "=" * 60)
print("AVERAGE MONTHLY PROFIT BY BUSINESS MODEL")
print("=" * 60)
print(avg_profit_by_channel)




total_investment = investment["cost"].sum()
print(f"\nTotal startup investment: Rs.{total_investment:,.0f}")

profit_df = profit_df.sort_values(["channel", "month"])
profit_df["cumulative_profit"] = (
    profit_df.groupby("channel")["net_profit"].cumsum() - total_investment
)

break_even = {}
for channel in profit_df["channel"].unique():
    sub = profit_df[profit_df["channel"] == channel].reset_index(drop=True)
    positive_months = sub[sub["cumulative_profit"] >= 0]
    if not positive_months.empty:
        month_index = positive_months.index[0] + 1  # 1-indexed month number
        break_even[channel] = month_index
    else:
        break_even[channel] = "Not within 12 months"

print("\n" + "=" * 60)
print("BREAK-EVEN MONTH BY CHANNEL")
print("=" * 60)
for ch, m in break_even.items():
    print(f"{ch:10s}: Month {m}")



revenue_by_plate = (
    sales.groupby("plate_size")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)
revenue_by_plate["pct_of_total"] = (
    revenue_by_plate["revenue"] / revenue_by_plate["revenue"].sum() * 100
).round(1)

print("\n" + "=" * 60)
print("REVENUE CONTRIBUTION BY PLATE SIZE")
print("=" * 60)
print(revenue_by_plate)


expense_breakdown = (
    expenses.groupby("expense_type")["amount"]
    .sum()
    .reset_index()
    .sort_values("amount", ascending=False)
)
expense_breakdown["pct_of_total"] = (
    expense_breakdown["amount"] / expense_breakdown["amount"].sum() * 100
).round(1)

print("\n" + "=" * 60)
print("EXPENSE BREAKDOWN (Full Year)")
print("=" * 60)
print(expense_breakdown)



retail_only = profit_df[profit_df["channel"] == "Retail"].copy()
avg_retail_profit = retail_only["net_profit"].mean()
retail_only["below_average"] = retail_only["net_profit"] < avg_retail_profit * 0.85

risky_months = retail_only[retail_only["below_average"]][["month", "net_profit"]]

print("\n" + "=" * 60)
print("MONTHS WITH SIGNIFICANT PROFIT DROP (Retail model, >15% below avg)")
print("=" * 60)
print(risky_months)



profit_df.to_csv("monthly_profit_by_channel.csv", index=False)
avg_profit_by_channel.to_csv("avg_profit_summary.csv")
revenue_by_plate.to_csv("revenue_by_plate_size.csv", index=False)
expense_breakdown.to_csv("expense_breakdown.csv", index=False)

print("\nExported: monthly_profit_by_channel.csv, avg_profit_summary.csv,")
print("          revenue_by_plate_size.csv, expense_breakdown.csv")
print("\nDone. These CSVs feed directly into Power BI or the dashboard charts.")

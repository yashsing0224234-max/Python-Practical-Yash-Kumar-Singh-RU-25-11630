# Name: Yash Kumar Singh
# Roll Number: RU-25-11630
# Unit: 5
# Question Number: 5.1

from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent


def main():
    sales = pd.read_csv(HERE / "sales_transactions.csv", parse_dates=["Date"])
    print("Original rows:", len(sales))
    sales = sales.drop_duplicates().set_index("Order_ID").sort_index()

    # Use the middle value for missing numbers and most common category for text.
    for column in ["Units_Sold", "Unit_Price"]:
        sales[column] = sales[column].fillna(sales[column].median())
    for column in ["Region", "Category", "Product"]:
        sales[column] = sales[column].fillna(sales[column].mode().iloc[0])

    # Reverse prices to demonstrate multiplication by matching Order_ID labels.
    prices = sales["Unit_Price"].sort_index(ascending=False)
    sales["Total_Sales"] = sales["Units_Sold"].mul(prices)
    print("Unique orders:", len(sales))
    print("\nNorth orders of at least 500 (loc):")
    print(sales.loc[(sales["Region"] == "North") & (sales["Total_Sales"] >= 500)])
    print("\nFirst three orders (iloc):")
    print(sales.iloc[:3])

    for group_columns in [["Region"], ["Category"], ["Region", "Category"]]:
        summary = sales.groupby(group_columns)["Total_Sales"].agg(["sum", "mean", "count"])
        print("\nSummary by " + ", ".join(group_columns))
        print(summary.round(2))
    print("\nDescriptive statistics:")
    print(sales[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))
    sales.to_csv(HERE / "cleaned_sales.csv", date_format="%Y-%m-%d")


if __name__ == "__main__":
    main()

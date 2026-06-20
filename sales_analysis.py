# ==========================================
# Project: Sales Analytics Dashboard
# Author: Sidharth Kamble
# Description:
# Analyze sales, profit, customers,
# products, categories and cities
# using Python and Pandas.
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import time


def main():

    """
    Sales Analytics Dashboard

    This project analyzes:
    - Sales Performance
    - Profit Performance
    - Product-wise Sales
    - Customer-wise Sales
    - Category-wise Sales
    - City-wise Sales

    It also creates charts and saves them
    in the visuals folder.
    """

    start_time = time.time()

    # ==========================================
    # Load Dataset
    # ==========================================

    df = pd.read_csv("data/sales_data.csv")

    # Display first 5 rows
    print(df.head())


    # ==========================================
    # Dataset Information
    # ==========================================

    print("\nDataset Information:")
    print(df.info())

    print("\nShape of Dataset:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns)


    # ==========================================
    # Missing Values
    # ==========================================

    print("\nMissing Values:")
    print(df.isnull().sum())


    # ==========================================
    # Sales and Profit Analysis
    # ==========================================

    total_sales = df["Sales"].sum()

    print("\nTotal Sales:")
    print(total_sales)

    total_profit = df["Profit"].sum()

    print("\nTotal Profit:")
    print(total_profit)


    # ==========================================
    # Product-wise Sales Analysis
    # ==========================================

    product_sales = df.groupby("Product")["Sales"].sum()

    print("\nProduct-wise Sales:")
    print(product_sales)


    # ==========================================
    # Customer-wise Sales Analysis
    # ==========================================

    customer_sales = df.groupby("Customer_Name")["Sales"].sum()

    customer_sales = customer_sales.sort_values(ascending=False)

    print("\nCustomer-wise Sales:")
    print(customer_sales)


    # ==========================================
    # Category-wise Sales Analysis
    # ==========================================

    category_sales = df.groupby("Category")["Sales"].sum()

    print("\nCategory-wise Sales:")
    print(category_sales)


    # ==========================================
    # City-wise Sales Analysis
    # ==========================================

    city_sales = df.groupby("City")["Sales"].sum()

    print("\nCity-wise Sales:")
    print(city_sales)

    # Find city with highest sales
    top_city = city_sales.idxmax()
    top_city_sales = city_sales.max()

    print("\nTop City:")
    print(top_city)

    print("\nSales Amount:")
    print(top_city_sales)

    # Find city with lowest sales
    poor_city = city_sales.idxmin()
    poor_city_amount = city_sales.min()

    print("\nPoor City:")
    print(poor_city)

    print("\nPoor City Amount:")
    print(poor_city_amount)


    # ==========================================
    # Product-wise Sales Bar Chart
    # ==========================================

    product_sales.plot(kind="bar")

    plt.title("Product Wise Sales")
    plt.xlabel("Product")
    plt.ylabel("Sales")

    plt.savefig("visuals/product_sales_chart.png")

    plt.show()


    # ==========================================
    # City-wise Sales Bar Chart
    # ==========================================

    city_sales.plot(kind="bar")

    plt.title("City Wise Sales")
    plt.xlabel("City")
    plt.ylabel("Sales")

    plt.savefig("visuals/city_sales_chart.png")

    plt.show()


    # ==========================================
    # Product-wise Profit Analysis
    # ==========================================

    product_profit = df.groupby("Product")["Profit"].sum()

    print("\nProduct-wise Profit:")
    print(product_profit)

    highest_profit = product_profit.max()

    print("\nHighest Profit:")
    print(highest_profit)

    lowest_profit = product_profit.min()

    print("\nLowest Profit:")
    print(lowest_profit)


    # ==========================================
    # Product-wise Profit Bar Chart
    # ==========================================

    product_profit.plot(kind="bar")

    plt.title("Product Wise Profit")
    plt.xlabel("Product")
    plt.ylabel("Profit")

    plt.savefig("visuals/product_profit_chart.png")

    plt.show()

    end_time = time.time()

    print("\nExecution Time:")
    print(end_time - start_time)

if __name__ == "__main__":
    main()
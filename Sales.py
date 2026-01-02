import pandas as pd

# Load Dataset
try:
    data = pd.read_csv(
        r"C:\Users\Someshwari\Downloads\superstore.csv.zip"
    )
    print("CSV file loaded successfully!")
except FileNotFoundError:
    print("Error: superstore.csv file not found. Please check file location.")
    exit()

print("===================================")
print("      SALES REPORT GENERATOR       ")
print("===================================")

# Menu Driven Program
while True:
    print("\nMenu:")
    print("1.Show Total Sales")
    print("2.Show Total Profit")
    print("3.Category-wise Sales Report")
    print("4.Year-wise Sales Report")
    print("5.State-wise Sales Report")
    print("6.Top N Products by Sales")
    print("7.Exit")

    choice = input("Enter your choice (1-7): ")

    # Total Sales
    if choice == "1":
        total_sales = data["Sales"].sum()
        print("\nTotal Sales =", round(total_sales, 2))

    # Total Profit
    elif choice == "2":
        total_profit = data["Profit"].sum()
        print("\nTotal Profit =", round(total_profit, 2))

    # Category-wise Sales
    elif choice == "3":
        category_sales = {}
        for i in range(len(data)):
            category = data.loc[i,"Category"]
            sales = data.loc[i,"Sales"]
            if category in category_sales:
                category_sales[category] = category_sales[category] + sales
            else:
                category_sales[category] = sales
        print("\nCategory-wise Sales Report:")
        for key,value in category_sales.items():
            print(key,":",round(value,2))

    # Year-wise Sales
    elif choice == "4":
        year_sales = {}
        for i in range(len(data)):
            year = data.loc[i,"Year"]
            sales = data.loc[i,"Sales"]
            if year in year_sales:
                year_sales[year] = year_sales[year] + sales
            else:
                year_sales[year] = sales
        print("\nYear-wise Sales Report:")
        for key,value in year_sales.items():
            print(key,":",round(value,2))

    # State-wise Sales
    elif choice == "5":
        state_name = input("Enter State Name: ")
        total_sales = 0
        found = False
        for i in range(len(data)):
            state = data.loc[i,"State"]
            sales = data.loc[i,"Sales"]
            if state.lower() == state_name.lower():
                total_sales = total_sales + sales
                found = True
        if found:
            print("\nSales in", state_name, "=", round(total_sales, 2))
        else:
            print("No records found for this state.")

    # Products by Sales
    elif choice == "6":
        n = int(input("Enter number of top products: "))
        product_sales = {}

        # Store product-wise sales
        for i in range(len(data)):
            product = data.loc[i,"Product.Name"]
            sales = data.loc[i,"Sales"]
            if product in product_sales:
                product_sales[product] = product_sales[product] + sales
            else:
                product_sales[product] = sales
        n = min(n,len(product_sales))
        print("\nTop", n, "Products by Sales:")
        
        # Find top products one by one
        for _ in range(n):
            max_products = None
            max_sales = 0
            for product in product_sales:
                if product_sales[product] > max_sales:
                    max_sales = product_sales[product]
                    max_products = product
            print(max_products, ":", round(max_sales, 2))
            product_sales[max_products] = 0

    # Exit
    elif choice == "7":
        print("\nExiting Sales Report Generator...")
        break

    else:
        print("\nInvalid choice! Please try again.")







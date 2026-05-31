stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150
}

total_investment = 0

print("Stock Portfolio Tracker")
print("Available Stocks: AAPL, TSLA, GOOG")

while True:

    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stocks:

        quantity = int(input("Enter quantity: "))

        value = stocks[stock_name] * quantity

        total_investment += value

        print("Investment Value =", value)

    else:
        print("Stock not found.")

print("\nTotal Investment Value =", total_investment)

with open("portfolio.txt", "w") as file:
    file.write(f"Total Investment Value = {total_investment}")

print("Result saved to portfolio.txt")
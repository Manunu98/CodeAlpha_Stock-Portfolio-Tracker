
import csv

# Hardcoded stock prices
stock_prices = {
    "AAPL": 185.22,
    "GOOGL": 129.19,
    "TSLA": 244.12,
    "AMZN": 139.90,
    "MSFT": 356.48
}

# Collect user input
portfolio = {}
print("Enter your stock portfolio (type 'done' to finish):")
while True:
    stock = input("Stock symbol (e.g., AAPL): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("Stock not found in price list. Try again.")
        continue
    try:
        quantity = int(input(f"How many shares of {stock}? "))
        if quantity < 0:
            raise ValueError
        portfolio[stock] = portfolio.get(stock, 0) + quantity
    except ValueError:
        print("Please enter a valid positive number.")

# Calculate total investment
total_investment = 0
portfolio_data = []

print("\nYour Portfolio:")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_investment += value
    print(f"{stock}: {qty} shares @ ${price:.2f} = ${value:.2f}")
    portfolio_data.append([stock, qty, price, value])

print(f"\nTotal Investment Value: ${total_investment:.2f}")

# Save to CSV
csv_file = "stock_portfolio.csv"
with open(csv_file, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Stock", "Quantity", "Price", "Value"])
    writer.writerows(portfolio_data)
    writer.writerow(["", "", "Total", total_investment])

print(f"\nPortfolio saved to {csv_file}")
# Stock Portfolio Tracker

# - Hardcoded stock prices in dictionary

# - User inputs stock name and quantity

# - Calculates total investment

# - Optionally saves results to file (.txt or .csv)

# Hardcoded stock prices

stock_prices = {
"AAPL": 180,
"TSLA": 250,
"GOOG": 140,
"MSFT": 300,
"AMZN": 130
}

portfolio = {}
total_investment = 0

print("Welcome to Stock Portfolio Tracker!")
print("Available stocks and prices:", stock_prices)
print("Enter 'done' when finished.\n")

# User input loop

while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("Stock not available. Try again.\n")
        continue
    try:
        quantity = int(input(f"Enter quantity of {stock}: "))
    except ValueError:
        print("Invalid quantity. Try again.\n")
        continue
    portfolio[stock] = portfolio.get(stock, 0) + quantity
    total_investment += stock_prices[stock] * quantity
    print(f"Added {quantity} of {stock}.\n")

# Display results
print("\n--- Portfolio Summary ---")
for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    print(f"{stock}: {qty} shares x ${stock_prices[stock]} = ${value}")
    print(f"\nTotal Investment: ${total_investment}")

# Optional save to file

save_choice = input("\nSave results to file? (y/n): ").lower()
if save_choice == "y":
    file_type = input("Save as .txt or .csv? ").lower()
if file_type == "txt":
    with open("portfolio.txt", "w") as f:
        f.write("--- Portfolio Summary ---\n")
        for stock, qty in portfolio.items():
            f.write(f"{stock}: {qty} shares x ${stock_prices[stock]} = ${stock_prices[stock]*qty}\n")
            f.write(f"\nTotal Investment: ${total_investment}\n")
            print("Saved to portfolio.txt")
elif file_type == "csv":
    import csv
    with open("portfolio.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock", "Quantity", "Price", "Value"])
    for stock, qty in portfolio.items():
        writer.writerow([stock, qty, stock_prices[stock], stock_prices[stock]*qty])
        writer.writerow(["TOTAL", "", "", total_investment])
        print("Saved to portfolio.csv")
    else:
        print("Invalid choice. Not saved.")

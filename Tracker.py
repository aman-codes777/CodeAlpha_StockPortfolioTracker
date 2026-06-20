import os

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 185,
    "MSFT": 420,
    "META": 500,
    "NFLX": 650,
}

portfolio = {}

def show_available_stocks():
    print("\n📈 Available Stocks:")
    print("-" * 30)
    for stock, price in stock_prices.items():
        print(f"  {stock} : ${price}")
    print("-" * 30)

def add_stock():
    show_available_stocks()
    name = input("Enter Stock Name (e.g. AAPL): ").upper()

    if name not in stock_prices:
        print("❌ Stock not found!")
        return

    quantity = input(f"Enter quantity for {name}: ")

    if not quantity.isdigit():
        print("❌ Invalid quantity!")
        return

    quantity = int(quantity)

    if name in portfolio:
        portfolio[name] += quantity
    else:
        portfolio[name] = quantity

    print(f"✅ {quantity} shares of {name} added!")

def view_portfolio():
    if not portfolio:
        print("⚠️ Portfolio is empty!")
        return

    print("\n📊 Your Portfolio:")
    print("-" * 45)
    print(f"{'Stock':<10} {'Qty':<10} {'Price':<10} {'Total':<10}")
    print("-" * 45)

    total_investment = 0

    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        total = price * qty
        total_investment += total
        print(f"{stock:<10} {qty:<10} ${price:<10} ${total:<10}")

    print("-" * 45)
    print(f"💰 Total Investment: ${total_investment}")
    print("-" * 45)

def save_portfolio():
    if not portfolio:
        print("⚠️ Portfolio is empty!")
        return

    choice = input("Save as (1) .txt or (2) .csv? Enter 1 or 2: ")

    if choice == "1":
        filename = "portfolio.txt"
        with open(filename, "w") as f:
            f.write("Stock Portfolio\n")
            f.write("-" * 40 + "\n")
            total_investment = 0
            for stock, qty in portfolio.items():
                price = stock_prices[stock]
                total = price * qty
                total_investment += total
                f.write(f"{stock} | Qty: {qty} | Price: ${price} | Total: ${total}\n")
            f.write("-" * 40 + "\n")
            f.write(f"Total Investment: ${total_investment}\n")
        print(f"✅ Portfolio saved as {filename}")

    elif choice == "2":
        filename = "portfolio.csv"
        with open(filename, "w") as f:
            f.write("Stock,Quantity,Price,Total\n")
            total_investment = 0
            for stock, qty in portfolio.items():
                price = stock_prices[stock]
                total = price * qty
                total_investment += total
                f.write(f"{stock},{qty},{price},{total}\n")
            f.write(f"Total Investment,,, ${total_investment}\n")
        print(f"✅ Portfolio saved as {filename}")

    else:
        print("❌ Invalid choice!")

def remove_stock():
    if not portfolio:
        print("⚠️ Portfolio is empty!")
        return

    name = input("Enter Stock Name to remove: ").upper()

    if name not in portfolio:
        print("❌ Stock not in portfolio!")
        return

    del portfolio[name]
    print(f"✅ {name} removed from portfolio!")

def main():
    print("=" * 40)
    print("   📊 Stock Portfolio Tracker 📊")
    print("=" * 40)

    while True:
        print("\n📌 Menu:")
        print("  1. Add Stock")
        print("  2. View Portfolio")
        print("  3. Remove Stock")
        print("  4. Save Portfolio")
        print("  5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_stock()
        elif choice == "2":
            view_portfolio()
        elif choice == "3":
            remove_stock()
        elif choice == "4":
            save_portfolio()
        elif choice == "5":
            print("👋 Goodbye! Happy Investing! 💰")
            break
        else:
            print("❌ Invalid choice! Try again.")

if __name__ == "__main__":
    main()
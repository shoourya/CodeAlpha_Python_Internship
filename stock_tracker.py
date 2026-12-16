"""CodeAlpha Python Internship - Task 2: Stock Portfolio Tracker"""

# Hardcoded stock prices (per share)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 125,
}


def show_available_stocks():
    print("\nAvailable stocks and prices:")
    for name, price in STOCK_PRICES.items():
        print(f"  {name}: ${price}")
    print()


def get_portfolio():
    """Ask the user for stock names and quantities. Returns a dict."""
    portfolio = {}
    print("Enter your stocks. Type 'done' when finished.")

    while True:
        name = input("Stock name: ").upper().strip()

        if name == "DONE":
            break
        if name not in STOCK_PRICES:
            print("Stock not found. Please choose from the available list.")
            continue

        try:
            quantity = int(input(f"Quantity of {name}: "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        # If the stock is entered again, add to the existing quantity
        portfolio[name] = portfolio.get(name, 0) + quantity

    return portfolio


def calculate_total(portfolio):
    """Return the total investment value."""
    return sum(STOCK_PRICES[name] * qty for name, qty in portfolio.items())


def save_to_file(portfolio, total, filename="portfolio.txt"):
    with open(filename, "w") as f:
        f.write("Stock Portfolio Summary\n")
        f.write("-----------------------\n")
        for name, qty in portfolio.items():
            value = STOCK_PRICES[name] * qty
            f.write(f"{name}: {qty} shares x ${STOCK_PRICES[name]} = ${value}\n")
        f.write("-----------------------\n")
        f.write(f"Total investment: ${total}\n")
    print(f"Result saved to {filename}")


def main():
    print("=== Stock Portfolio Tracker ===")
    show_available_stocks()

    portfolio = get_portfolio()
    if not portfolio:
        print("No stocks entered.")
        return

    print("\n--- Your Portfolio ---")
    for name, qty in portfolio.items():
        print(f"{name}: {qty} shares x ${STOCK_PRICES[name]} = ${STOCK_PRICES[name] * qty}")

    total = calculate_total(portfolio)
    print(f"\nTotal investment value: ${total}")

    save = input("\nSave result to a file? (y/n): ").lower().strip()
    if save == "y":
        save_to_file(portfolio, total)


if __name__ == "__main__":
    main()

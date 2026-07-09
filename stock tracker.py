"""
Stock Portfolio Tracker
=======================
A simple console-based stock tracker that calculates total investment
value based on hardcoded stock prices and user-provided quantities.

Concepts used: dictionary, input/output, basic arithmetic, file handling
"""

import csv
import os
from datetime import datetime

# ── 1. Hardcoded stock prices (in USD) ───────────────────────────────────────
STOCK_PRICES = {
    "AAPL":  180,   # Apple
    "TSLA":  250,   # Tesla
    "GOOGL": 140,   # Google
    "AMZN":  178,   # Amazon
    "MSFT":  415,   # Microsoft
    "NFLX":  485,   # Netflix
    "META":  505,   # Meta
    "NVDA":  875,   # NVIDIA
}

# ── 2. Helper: display all available stocks ───────────────────────────────────
def show_available_stocks():
    print("\n  ┌─────────────────────────────────────┐")
    print("  │      📈  AVAILABLE STOCKS           │")
    print("  ├──────────────┬──────────────────────┤")
    print("  │   Symbol     │   Price (USD)        │")
    print("  ├──────────────┼──────────────────────┤")
    for symbol, price in STOCK_PRICES.items():
        print(f"  │   {symbol:<10}  │   ${price:<18} │")
    print("  └──────────────┴──────────────────────┘\n")


# ── 3. Helper: get a valid stock symbol from the user ─────────────────────────
def get_stock_symbol():
    while True:
        symbol = input("  Enter stock symbol (or 'done' to finish): ").strip().upper()
        if symbol == "DONE":
            return None
        if symbol in STOCK_PRICES:
            return symbol
        print(f"  ⚠  '{symbol}' not found. Please choose from the list above.\n")


# ── 4. Helper: get a valid positive integer quantity ─────────────────────────
def get_quantity(symbol):
    while True:
        try:
            qty = int(input(f"  How many shares of {symbol}? ").strip())
            if qty <= 0:
                print("  ⚠  Please enter a number greater than 0.\n")
            else:
                return qty
        except ValueError:
            print("  ⚠  Invalid input. Please enter a whole number.\n")


# ── 5. Display the portfolio summary ─────────────────────────────────────────
def display_portfolio(portfolio):
    print("\n  ┌──────────────────────────────────────────────────────────┐")
    print("  │                  📊  PORTFOLIO SUMMARY                   │")
    print("  ├────────────┬──────────┬────────────┬─────────────────────┤")
    print("  │  Symbol    │  Price   │  Quantity  │  Total Value        │")
    print("  ├────────────┼──────────┼────────────┼─────────────────────┤")

    grand_total = 0
    rows = []
    for symbol, qty in portfolio.items():
        price       = STOCK_PRICES[symbol]
        total_value = price * qty
        grand_total += total_value
        rows.append((symbol, price, qty, total_value))
        print(f"  │  {symbol:<10}│  ${price:<7}│  {qty:<10}│  ${total_value:<19,} │")

    print("  ├────────────┴──────────┴────────────┼─────────────────────┤")
    print(f"  │            GRAND TOTAL             │  ${grand_total:<19,} │")
    print("  └────────────────────────────────────┴─────────────────────┘\n")

    return rows, grand_total


# ── 6. Save results to a file ─────────────────────────────────────────────────
def save_results(rows, grand_total):
    print("  How would you like to save the results?")
    print("  [1] Save as .txt")
    print("  [2] Save as .csv")
    print("  [3] Don't save")

    while True:
        choice = input("\n  Enter choice (1/2/3): ").strip()
        if choice in ("1", "2", "3"):
            break
        print("  ⚠  Please enter 1, 2, or 3.")

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    if choice == "1":
        filename = f"portfolio_{timestamp}.txt"
        with open(filename, "w") as f:
            f.write("=" * 55 + "\n")
            f.write("         STOCK PORTFOLIO SUMMARY\n")
            f.write(f"         Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 55 + "\n\n")
            f.write(f"  {'Symbol':<10} {'Price':>10} {'Quantity':>10} {'Total Value':>15}\n")
            f.write("-" * 55 + "\n")
            for symbol, price, qty, total in rows:
                f.write(f"  {symbol:<10} ${price:>9} {qty:>10} ${total:>14,}\n")
            f.write("-" * 55 + "\n")
            f.write(f"  {'GRAND TOTAL':<32} ${grand_total:>14,}\n")
        print(f"\n  ✅  Saved as '{filename}' in the current folder.")

    elif choice == "2":
        filename = f"portfolio_{timestamp}.csv"
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Symbol", "Price (USD)", "Quantity", "Total Value (USD)"])
            for symbol, price, qty, total in rows:
                writer.writerow([symbol, price, qty, total])
            writer.writerow([])
            writer.writerow(["GRAND TOTAL", "", "", grand_total])
        print(f"\n  ✅  Saved as '{filename}' in the current folder.")

    else:
        print("\n  Results not saved.")


# ── 7. Main program ───────────────────────────────────────────────────────────
def main():
    print("\n" + "=" * 55)
    print("       💹  STOCK PORTFOLIO TRACKER")
    print("=" * 55)

    while True:
        portfolio = {}   # { "AAPL": quantity, ... }

        show_available_stocks()
        print("  Enter stock symbols and quantities to build your portfolio.")
        print("  Type 'done' when finished.\n")

        # ── Input loop ────────────────────────────────────────────────────
        while True:
            symbol = get_stock_symbol()
            if symbol is None:
                if not portfolio:
                    print("  ⚠  You haven't added any stocks yet. Add at least one.\n")
                    continue
                break

            if symbol in portfolio:
                print(f"  ℹ  You already added {symbol}. "
                      f"Current quantity: {portfolio[symbol]}")
                overwrite = input("  Overwrite quantity? (yes/no): ").strip().lower()
                if overwrite not in ("yes", "y"):
                    continue

            qty = get_quantity(symbol)
            portfolio[symbol] = qty
            price = STOCK_PRICES[symbol]
            print(f"  ✅  Added {qty} x {symbol} @ ${price} "
                  f"= ${qty * price:,}\n")

        # ── Display & save ────────────────────────────────────────────────
        rows, grand_total = display_portfolio(portfolio)
        save_results(rows, grand_total)

        # ── Play again? ───────────────────────────────────────────────────
        print()
        again = input("  Track another portfolio? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\n  Thank you for using Stock Portfolio Tracker! Goodbye 👋\n")
            break


if __name__ == "__main__":
    main()

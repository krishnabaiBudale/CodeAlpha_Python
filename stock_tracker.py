# 1. Hardcoded dictionary defining stock prices
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 400,
    "GOOGL": 150,
    "AMZN": 175
}

def main():
    portfolio = {}
    total_investment = 0.0

    print("Welcome to the Stock Portfolio Tracker!")
    print("Available stocks and prices:", STOCK_PRICES)
    print("Type 'done' when you are finished entering stocks.\n")

    # 2. User inputs stock names and quantity
    while True:
        stock_name = input("Enter stock name (e.g., AAPL): ").upper().strip()
        
        if stock_name == 'DONE':
            break
            
        if stock_name not in STOCK_PRICES:
            print("Error: Stock not found in our database. Please try again.")
            continue

        try:
            quantity = int(input(f"Enter quantity for {stock_name}: "))
            if quantity <= 0:
                print("Quantity must be a positive number.")
                continue
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        # 3. Basic arithmetic to calculate cost
        cost = STOCK_PRICES[stock_name] * quantity
        
        # Update portfolio dictionary
        if stock_name in portfolio:
            portfolio[stock_name] += quantity
        else:
            portfolio[stock_name] = quantity
            
        total_investment += cost
        print(f"Added {quantity} shares of {stock_name}. Cost: ${cost:.2f}\n")

    # Display total investment value
    print("\n--- Portfolio Summary ---")
    for stock, qty in portfolio.items():
        print(f"{stock}: {qty} shares @ ${STOCK_PRICES[stock]} = ${qty * STOCK_PRICES[stock]:.2f}")
    
    print(f"\nTotal Investment Value: ${total_investment:.2f}")

    # 4. Optional: Save the result in a .txt file
    if portfolio:
        save_choice = input("\nDo you want to save this summary to a file? (y/n): ").lower()
        if save_choice == 'y':
            try:
                with open("portfolio_summary.txt", "w") as file:
                    file.write("Stock Portfolio Summary\n")
                    file.write("========================\n")
                    for stock, qty in portfolio.items():
                        file.write(f"{stock}: {qty} shares @ ${STOCK_PRICES[stock]} = ${qty * STOCK_PRICES[stock]:.2f}\n")
                    file.write("========================\n")
                    file.write(f"Total Investment: ${total_investment:.2f}\n")
                print("Successfully saved to 'portfolio_summary.txt'.")
            except Exception as e:
                print(f"An error occurred while saving the file: {e}")

if __name__ == "__main__":
    main()
# Stock Portfolio Tracker
def stock_portfolio():
    portfolio = {}
    print("===================================")
    print("       STOCK PORTFOLIO TRACKER")
    print("===================================")
    while True:
        print("\n1. Add Stock")
        print("2. View Portfolio")
        print("3. Calculate Total Investment")
        print("4. Exit")
        choice = input("\nEnter your choice: ")
        if choice == "1":
            name = input("Enter stock name: ").strip()
            if not name:
                print("Stock name cannot be empty.")
                continue
            try:
                price = float(input("Enter stock price: "))
                quantity = int(input("Enter quantity: "))

                if price <= 0 or quantity <= 0:
                    print("Price and quantity must be positive.")
                    continue
                portfolio[name] = {
                    "price": price,
                    "quantity": quantity
                }
                print("Stock added successfully!")
            except ValueError:
                print("Please enter valid numbers.")
        elif choice == "2":
            if not portfolio:
                print("Portfolio is empty.")
            else:
                print("\n--- Your Stock Portfolio ---")

                for name, details in portfolio.items():
                    total = details["price"] * details["quantity"]

                    print("\nStock Name:", name)
                    print("Stock Price: Rs.", details["price"])
                    print("Quantity:", details["quantity"])
                    print("Investment Value: Rs.", total)
        elif choice == "3":
            total_investment = 0

            for details in portfolio.values():
                total_investment += (
                    details["price"] * details["quantity"])
            print("\nTotal Investment: Rs.",
                  total_investment)
        elif choice == "4":
            print("\nThank you for using Stock Portfolio Tracker!")
            break
        else:
            print("Invalid choice. Please try again.")
stock_portfolio()

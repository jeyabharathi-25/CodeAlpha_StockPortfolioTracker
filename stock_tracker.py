prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 150,
    "MSFT": 300
}

total_value = 0

print("===== STOCK PORTFOLIO TRACKER =====")

n = int(input("Enter number of stocks: "))

for i in range(n):
    stock = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock in prices:
        investment = prices[stock] * quantity
        total_value += investment
        print("Investment Value:", investment)
    else:
        print("Stock not available.")

print("\nTotal Portfolio Value:", total_value)

choice = input("Save result to file? (yes/no): ").lower()

if choice == "yes":
    file = open("portfolio.txt", "w")
    file.write("Total Portfolio Value = ")
    file.write(str(total_value))
    file.close()
    print("Result saved in portfolio.txt")
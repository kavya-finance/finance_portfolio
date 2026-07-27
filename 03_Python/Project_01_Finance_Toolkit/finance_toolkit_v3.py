def profit_loss():
    buy_price = float(input("Enter Buy Price (₹): "))
    sell_price = float(input("Enter Sell Price (₹): "))

    profit = sell_price - buy_price
    return_percent = (profit / buy_price) * 100

    print(f"\nProfit/Loss: ₹{profit:.2f}")
    print(f"Return: {return_percent:.2f}%")

    if profit > 0:
        print("Profit 📈")
    elif profit < 0:
        print("Loss 📉")
    else:
        print("No Profit No Loss")


def simple_interest():
    principal = float(input("Principal (₹): "))
    rate = float(input("Rate (%): "))
    time = float(input("Time (years): "))

    interest = (principal * rate * time) / 100

    print(f"\nSimple Interest = ₹{interest:.2f}")


while True:

    print("\n====== Finance Toolkit ======")
    print("1. Profit/Loss Calculator")
    print("2. Simple Interest Calculator")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        profit_loss()

    elif choice == "2":
        simple_interest()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice")
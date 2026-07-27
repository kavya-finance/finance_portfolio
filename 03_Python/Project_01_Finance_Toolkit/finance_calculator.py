print("====== Finance Toolkit ======")
print("1. Profit/Loss Calculator")
print("2. Simple Interest Calculator")
print("3. Exit")

choice = input("Enter your choice: ")

if choice == "1":

    buy_price = float(input("Enter Buy Price (₹): "))
    sell_price = float(input("Enter Sell Price (₹): "))

    profit = sell_price - buy_price
    return_percent = (profit / buy_price) * 100

    print(f"Profit/Loss: ₹{profit:.2f}")
    print(f"Return: {return_percent:.2f}%")

    if profit > 0:
        print("Profit 📈")
    elif profit < 0:
        print("Loss 📉")
    else:
        print("No Profit No Loss")

elif choice == "2":
    principal = float(input("Principal (₹): "))
    rate = float(input("Rate (%): "))
    time = float(input("Time (years): "))

    interest = (principal * rate * time) / 100
    print(f"Simple Interest = ₹{interest:.2f}")

elif choice == "3":
    print("Thank you!")

else:
    print("Invalid choice")
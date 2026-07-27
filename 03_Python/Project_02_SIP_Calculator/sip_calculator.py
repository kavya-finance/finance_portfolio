print("===== SIP Calculator =====")

monthly_investment = float(input("Monthly Investment (₹): "))
annual_return = float(input("Expected Annual Return (%): "))
years = int(input("Investment Period (Years): "))
monthly_return = annual_return / 12 / 100
months = years * 12
future_value = 0
for month in range(months):
 future_value = (future_value + monthly_investment) * (1 + monthly_return)
total_invested = monthly_investment * months
profit = future_value - total_invested
print("\n===== Results =====")
print(f"Total Invested: ₹{total_invested:,.2f}")
print(f"Estimated Future Value: ₹{future_value:,.2f}")
print(f"Estimated Profit: ₹{profit:,.2f}")
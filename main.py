views = int(input("Total views: "))
rpm = float(input("Revenue per 1000 views: "))
cost = float(input("Production cost: "))

revenue = (views / 1000) * rpm
profit = revenue - cost
print(f"Revenue: ${revenue:.2f}")
print(f"Profit: ${profit:.2f}")

if profit > 0:
    print("Profitable!")
elif profit == 0:
    print("Break-even!")
else:
    print("Losing money!")




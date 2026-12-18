import matplotlib.pyplot as plt

months = [1, 2, 3, 4, 5]

sales1 = [100, 150, 120, 200, 250]
sales2 = [80, 120, 160, 180, 220]

plt.plot(months, sales1, label="Product A")
plt.plot(months, sales2, label="Product B")

plt.xlabel("Months")
plt.ylabel("Sales")
plt.title("Product Sales Comparison")
plt.legend()
plt.show()
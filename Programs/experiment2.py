import numpy as np

sales_data = np.array([
    [100, 200, 300],
    [400, 500, 600],
    [700, 800, 900]
])

average_price = np.mean(sales_data)

print("Sales data:")
print(sales_data)
print("Average price of all products:", average_price)

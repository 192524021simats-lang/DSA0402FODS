import numpy as np

# Sample house_data array: bedrooms, square_feet, sale_price
house_data = np.array([
    [3, 1500, 450000],
    [5, 2200, 650000],
    [4, 1900, 550000],
    [6, 2800, 850000],
    [5, 2400, 700000]
])

selected_houses = house_data[house_data[:, 0] > 4]
sale_prices = selected_houses[:, 2]

if sale_prices.size > 0:
    average_price = np.mean(sale_prices)
    print("Number of houses with more than 4 bedrooms:", sale_prices.size)
    print(f"Average sale price: Rs. {average_price:.2f}")
else:
    print("No houses have more than 4 bedrooms.")

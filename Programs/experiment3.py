import numpy as np
from pathlib import Path

# Columns: bedrooms, square_feet, sale_price
csv_path = Path(__file__).with_name("house_data.csv")
house_data = np.genfromtxt(csv_path, delimiter=",", skip_header=1)

# Select houses with more than four bedrooms.
selected_houses = house_data[house_data[:, 0] > 4]
sale_prices = selected_houses[:, 2]

if sale_prices.size > 0:
    average_price = np.mean(sale_prices)
    print("Number of houses with more than 4 bedrooms:", sale_prices.size)
    print(f"Average sale price: Rs. {average_price:.2f}")
else:
    print("No houses have more than 4 bedrooms.")

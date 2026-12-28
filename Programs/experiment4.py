import numpy as np

# Sales in rupees for Q1, Q2, Q3, and Q4
sales_data = np.array([120000, 150000, 180000, 210000])

total_sales = np.sum(sales_data)
if sales_data[0] != 0:
    percentage_increase = ((sales_data[3] - sales_data[0]) / sales_data[0]) * 100
    print("Total annual sales: Rs.", total_sales)
    print(f"Percentage increase from Q1 to Q4: {percentage_increase:.2f}%")
else:
    print("Total annual sales: Rs.", total_sales)
    print("Percentage change is undefined because Q1 sales are zero.")

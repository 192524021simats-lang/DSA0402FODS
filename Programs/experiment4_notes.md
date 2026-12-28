# Experiment 4: Annual Sales and Percentage Increase

## Aim
To calculate total yearly sales and the percentage increase from the first quarter to the fourth quarter using NumPy.

## Procedure
1. Import NumPy.
2. Create a one-dimensional array containing sales from Q1 through Q4.
3. Use `np.sum()` to calculate total annual sales.
4. Subtract Q1 sales from Q4 sales, divide by Q1 sales, and multiply by 100.
5. Display the total and percentage increase.

## Algorithm
1. Start.
2. Initialize the four quarterly sales values.
3. Find total = SUM(sales_data).
4. If Q1 is nonzero, compute percentage = (Q4 - Q1) / Q1 * 100.
5. Print the total and percentage (or undefined if Q1 is zero).
6. Stop.

## Pseudocode
```
BEGIN
  sales_data = [120000, 150000, 180000, 210000]
  total = SUM(sales_data)
  IF sales_data[0] != 0 THEN
    percentage = (sales_data[3] - sales_data[0]) / sales_data[0] * 100
    PRINT total, percentage
  ELSE
    PRINT total, "Percentage change undefined"
  END IF
END
```

## Input
| Quarter | Sales (Rs.) |
|---|---:|
| Q1 | 120000 |
| Q2 | 150000 |
| Q3 | 180000 |
| Q4 | 210000 |

## Python Code
See [experiment4.py](experiment4.py).

## Output
```text
Total annual sales: Rs. 660000
Percentage increase from Q1 to Q4: 75.00%
```

## Result
The total annual sales are Rs. 660000 and the sales increase from Q1 to Q4 is 75%.

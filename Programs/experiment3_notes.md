# Experiment 3: Average Sale Price of Houses with More Than Four Bedrooms

## Aim
To calculate the average sale price of houses having more than four bedrooms using NumPy array filtering.

## Procedure
1. Import NumPy and pathlib.
2. Read the sample CSV file into a NumPy array named `house_data`.
3. Select rows where the bedrooms column (index 0) is greater than 4.
4. Extract the sale price column (index 2).
5. Calculate the mean using `np.mean()`, checking that matching houses exist.
6. Display the result.

## Algorithm
1. Start.
2. Load the CSV data into a NumPy array.
3. Filter rows with bedroom count > 4.
4. Extract the prices of selected houses.
5. If the selected set is not empty, calculate their average.
6. Print the count and the average (or a no-match message).
7. Stop.

## Pseudocode
```
BEGIN
  house_data = LOAD_CSV("house_data.csv")
  selected = house_data[bedrooms > 4]
  prices = selected[sale_price_column]
  IF COUNT(prices) > 0 THEN
    average = MEAN(prices)
    PRINT COUNT(prices), average
  ELSE
    PRINT "No matching houses"
  END IF
END
```

## Input
Columns: bedrooms, square_feet, sale_price (see `house_data.csv`).

| Bedrooms | Square feet | Sale price (Rs.) |
|---:|---:|---:|
| 3 | 1500 | 450000 |
| 5 | 2200 | 650000 |
| 4 | 1900 | 550000 |
| 6 | 2800 | 850000 |
| 5 | 2400 | 700000 |

## Python Code
See [experiment3.py](experiment3.py).

## Output
```text
Number of houses with more than 4 bedrooms: 3
Average sale price: Rs. 733333.33
```

## Result
The average sale price among the three houses having more than four bedrooms is Rs. 733333.33.

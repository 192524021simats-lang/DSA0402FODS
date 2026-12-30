import numpy as np

# Fuel efficiency of four car models in miles per gallon (MPG)
fuel_efficiency = np.array([25, 30, 35, 40])

average_efficiency = np.mean(fuel_efficiency)
model_1 = fuel_efficiency[0]
model_2 = fuel_efficiency[3]

if model_1 != 0:
    improvement = ((model_2 - model_1) / model_1) * 100
    print(f"Average fuel efficiency: {average_efficiency:.2f} MPG")
    print(f"Percentage improvement from Model 1 to Model 4: {improvement:.2f}%")
else:
    print(f"Average fuel efficiency: {average_efficiency:.2f} MPG")
    print("Percentage improvement is undefined for zero initial MPG.")

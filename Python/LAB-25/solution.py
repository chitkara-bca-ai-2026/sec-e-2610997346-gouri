
import numpy as np

print("===================================")
print("     SCIENTIFIC DATA PROCESSING TOOL")
print("===================================")

# Step 1: Ask how many readings the user wants
n = int(input("How many readings do you want to enter? "))

# Step 2: Take readings from the user
readings = []

for i in range(n):
    value = float(input(f"Enter reading {i+1}: "))
    readings.append(value)

# Step 3: Convert the list into a NumPy array
readings = np.array(readings)

# Step 4: Display original array details
print("\n--- Array Details ---")

print("Original Readings:", readings)
print("Dimensions (ndim):", readings.ndim)
print("Shape:", readings.shape)
print("Total Items (size):", readings.size)
print("Data Type (dtype):", readings.dtype)

# Step 5: Create a baseline array of zeros
baseline = np.zeros(n)

print("Baseline (zeros):", baseline)

# Step 6: Take adjustment and multiplier values
print("\n--- Adjust Readings ---")

offset = float(input("Enter adjustment value to add: "))
factor = float(input("Enter multiplier value to scale: "))

# Step 7: Add offset to every reading
adjusted = readings + offset

# Step 8: Multiply every reading by the factor
scaled = readings * factor

# Step 9: Display adjusted arrays
print("\n--- Adjusted Array ---")

print("After adding", offset, ":", adjusted)
print("After multiplying by", factor, ":", scaled)

print("===================================")

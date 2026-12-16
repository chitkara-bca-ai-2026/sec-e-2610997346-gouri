
import numpy as np

print("===================================")
print("       DATA ANALYSIS & VARIATION TOOL")
print("===================================")

# Step 1: Ask how many values the user wants to analyze
n = int(input("How many values do you want to analyze? "))

# Step 2: Read values from the user
data = []

for i in range(n):
    value = float(input(f"Enter value {i+1}: "))
    data.append(value)

# Step 3: Convert list into NumPy array
data = np.array(data)

# Step 4: Calculate statistical measures
total = np.sum(data)
mean = np.mean(data)
minimum = np.min(data)
maximum = np.max(data)

# Step 5: Calculate variance and standard deviation
variance = np.var(data)
std_dev = np.std(data)

# Step 6: Display dataset summary
print("\n--- Dataset Summary ---")

print("Values Entered:", data)
print("Total Count:", data.size)
print("Sum:", round(total, 2))
print("Mean (Average):", round(mean, 2))
print("Minimum:", round(minimum, 2))
print("Maximum:", round(maximum, 2))

# Step 7: Display variation measures
print("\n--- Spread & Variation Measures ---")

print("Variance (var):", round(variance, 2))
print("Std Deviation (std):", round(std_dev, 2))

# Step 8: Give spread insight
if std_dev < 10:
    print("Spread Insight: Low variation (values stay close to the mean).")
else:
    print("Spread Insight: High variation (values are widely spread out).")

# Step 9: Filter values greater than the mean
print("\n--- Values Above Mean ---")

above_mean = data[data > mean]

print("Above-Mean Values:", above_mean)
print("Count Above Mean:", above_mean.size)

print("===================================")

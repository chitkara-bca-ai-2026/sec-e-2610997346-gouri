
import pandas as pd

print("=" * 45)
print("             SALES DATA ANALYSIS")
print("=" * 45)

# 1. Load Sales Data from CSV File

df = pd.read_csv("sales_data.csv")

print("\n--- 1. All Sales Transactions ---")
print(df.to_string(index=False))

# Display Dataset Information

print("\nDataset Shape:", df.shape)

print("\nFirst 5 Rows:")
print(df.head().to_string(index=False))


# 2. Filter Transactions by Minimum Amount

min_amt = float(input("\nEnter minimum amount to filter: "))

filtered_data = df[df['Amount'] >= min_amt]

print("\n--- 2. Transactions with Amount >=", min_amt, "---")

if not filtered_data.empty:
    print(filtered_data.to_string(index=False))
else:
    print("No matching transactions found.")

print("Total Matching Records:", filtered_data.shape[0])


# 3. Filter by City and Amount

city = input("\nEnter City Name to filter: ")

city_data = df[
    (df['City'].str.lower() == city.strip().lower()) &
    (df['Amount'] >= min_amt)
]

print("\n--- 3. Transactions in", city, "with Amount >=", min_amt, "---")

if not city_data.empty:
    print(city_data.to_string(index=False))
else:
    print("No matching transactions found.")

print("Total Matching Records:", city_data.shape[0])

print("\n" + "=" * 45)
print("          ANALYSIS COMPLETED")
print("=" * 45)

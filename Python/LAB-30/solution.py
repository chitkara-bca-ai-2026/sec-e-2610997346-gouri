
import pandas as pd

print("=" * 45)
print("          STATISTICAL DATA ANALYSIS")
print("=" * 45)

# 1. Load Sales Dataset

df = pd.read_csv("campus_sales.csv")

print("\n--- Sales Dataset ---")
print(df.to_string(index=False))


# 2. Calculate Statistical Values

print("\n--- Numerical Column Statistics ---")

print("\nUnits Sold:")
print("Mean:", df['Units_Sold'].mean())
print("Maximum:", df['Units_Sold'].max())
print("Minimum:", df['Units_Sold'].min())

print("\nRevenue:")
print("Mean:", df['Revenue'].mean())
print("Maximum:", df['Revenue'].max())
print("Minimum:", df['Revenue'].min())


# 3. Select Column for Analysis

col = input("\nSelect column (Units_Sold / Revenue): ")

if col in ['Units_Sold', 'Revenue']:

    print("\n--- Summary for", col, "---")

    print("Mean Value:", round(df[col].mean(), 2))
    print("Maximum Value:", df[col].max())
    print("Minimum Value:", df[col].min())

    # Find Record with Highest Value

    print("\n--- Record with Highest Value ---")

    max_value = df[col].max()
    print(df.loc[df[col] == max_value].to_string(index=False))

    # Find Record with Lowest Value

    print("\n--- Record with Lowest Value ---")

    min_value = df[col].min()
    print(df.loc[df[col] == min_value].to_string(index=False))

else:
    print("Invalid column name! Please select Units_Sold or Revenue.")

print("\n" + "=" * 45)
print("          ANALYSIS COMPLETED")
print("=" * 45)

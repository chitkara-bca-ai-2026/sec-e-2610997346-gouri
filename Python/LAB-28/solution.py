
import pandas as pd

print("=" * 45)
print("       EMPLOYEE RECORD MANAGEMENT SYSTEM")
print("=" * 45)

# 1. Create Employee DataFrame

employee_data = {
    'Emp_ID': [101, 102, 103, 104, 105],
    'Name': ['Aman', 'Riya', 'Karan', 'Neha', 'Vikram'],
    'Department': ['IT', 'HR', 'IT', 'Finance', 'HR'],
    'Salary': [55000, 48000, 62000, 58000, 64000]
}

df = pd.DataFrame(employee_data)

print("\n--- 1. Employee Table ---")
print(df.to_string(index=False))


# 2. Display Basic DataFrame Information

print("\n--- 2. Basic DataFrame Information ---")

print("Shape (Rows, Columns):", df.shape)
print("Column Names:", list(df.columns))

print("\nFirst 3 Rows:")
print(df.head(3).to_string(index=False))


# 3. Salary Summary and Bonus Column

print("\n--- 3. Salary Summary & Bonus Column ---")

print("Average Salary:", df['Salary'].mean())
print("Highest Salary:", df['Salary'].max())
print("Lowest Salary:", df['Salary'].min())

# Add Bonus Column (10% of Salary)

df['Bonus'] = df['Salary'] * 0.10

print("\nUpdated Table with 10% Bonus:")
print(df.to_string(index=False))


# 4. Search Employees by Department

department = input("\nEnter Department to search (IT / HR / Finance): ")

result = df[df['Department'] == department]

print("\n--- Employees in", department, "Department ---")

if not result.empty:
    print(result.to_string(index=False))
else:
    print("No employees found in this department.")

print("\n" + "=" * 45)
print("          PROGRAM COMPLETED")
print("=" * 45)

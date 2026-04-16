import pandas as pd
import os
import sys

# 1. ROBUST PATH SETUP
# This ensures Python looks in the same folder as this script for the CSV
script_dir = os.path.dirname(__file__)
file_path = os.path.join(script_dir, 'Employee_Salary_Dataset.csv')

# 2. LOAD DATA
try:
    df = pd.read_csv(file_path)
    print("Level 1 Task 1: Data Loaded Successfully!\n")
except FileNotFoundError:
    print(f"Error: Could not find 'Employee_Salary_Dataset.csv' at {file_path}")
    print("Ensure the CSV file is in the same folder as this script.")
    sys.exit()

# 3. BASIC EXPLORATION
print("--- First 5 Rows of Data ---")
print(df.head())

print("\n--- Dataset Info ---")
print(df.info())

# 4. DATA CLEANING (Stripping column names just in case)
df.columns = df.columns.str.strip()

# 5. ANALYSIS: AVERAGE SALARY BY EXPERIENCE
# Note: Check your CSV column names (e.g., 'Experience' or 'Experience_Years')
if 'Experience_Years' in df.columns and 'Salary' in df.columns:
    avg_salary = df.groupby('Experience_Years')['Salary'].mean()
    print("\n--- Average Salary by Years of Experience ---")
    print(avg_salary)
else:
    print("\nWarning: Columns 'Experience_Years' or 'Salary' not found.")
    print(f"Available columns are: {df.columns.tolist()}")

# 6. DATA SUMMARY
print("\n--- Statistical Summary ---")
print(df.describe())
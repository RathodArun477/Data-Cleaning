import pandas as pd
import numpy as np

# ============================================
# Step 1: Load Dataset
# ============================================
dataset = pd.read_csv("Task 1/Dataset/train.csv")

print("Dataset Shape: ")
print(dataset.shape)
print()

print("Dataset rows and columns: ")
print(dataset.head())
print()

# ============================================
# Step 2: Explore the Data
# ============================================
print("Data types: ")
print(dataset.dtypes)
print()

print("Null values in dataset: ")
print(dataset.isnull().sum())
print()

print("Duplicates in Dataset: ", end=" ")
print(dataset.duplicated().sum())
print()

# ============================================
# Step 3: Fix Missing Postal Codes
# ============================================
dataset['Postal Code'] = dataset['Postal Code'].fillna(5401)
dataset['Postal Code'] = dataset['Postal Code'].astype(int)

print("Removed null values in Postal Code: ", end=" ")
print(dataset['Postal Code'].isnull().sum())

print("Changed data type of Postal Code: ", end=" ")
print(dataset['Postal Code'].dtype)
print()

# ============================================
# Step 4: Fix Date Columns
# ============================================
dataset['Order Date'] = pd.to_datetime(dataset['Order Date'], format='%d/%m/%Y')
dataset['Ship Date'] = pd.to_datetime(dataset['Ship Date'], format='%d/%m/%Y')

print("Changed date to proper datetime format: ")
print(dataset['Order Date'].dtype)
print(dataset['Ship Date'].dtype)
print()

print(dataset[['Order Date', 'Ship Date']].head())
print()

# ============================================
# Step 5: Feature Engineering - Delivery Days
# ============================================
dataset['Delivery Days'] = (dataset['Ship Date'] - dataset['Order Date']).dt.days

print("Delivery Days: ")
print(dataset['Delivery Days'].head())
print()
print(dataset['Delivery Days'].describe())
print()

# ============================================
# Step 6: Drop Useless Column
# ============================================
dataset = dataset.drop(columns=['Country'])

print("Dropped 'Country' column.")
print(f"New shape: {dataset.shape}")
print()

# ============================================
# Step 7: Flag Sales Outliers
# ============================================
Q1 = dataset['Sales'].quantile(0.25)
Q3 = dataset['Sales'].quantile(0.75)
IQR = Q3 - Q1

dataset['Sales_Outlier'] = dataset['Sales'] > (Q3 + 1.5 * IQR)

print(f'Q1: {Q1}')
print(f'Q3: {Q3}')
print(f'IQR: {IQR}')
print(f'Outlier threshold: {Q3 + 1.5 * IQR}')
print(f'Total outliers flagged: {dataset["Sales_Outlier"].sum()}')
print()

# ============================================
# Step 8: Save Cleaned Dataset
# ============================================
dataset.to_csv('Task 1/cleaned_superstore.csv', index=False)

print("\n===== CLEANING COMPLETE =====")
print(f"Original columns : 18 | Final columns : {dataset.shape[1]}")
print(f"Missing values remaining : {dataset.isnull().sum().sum()}")
print(f"Outliers flagged : {dataset['Sales_Outlier'].sum()}")
print(f"New columns added : Delivery Days, Sales_Outlier")
print(f"Dropped columns  : Country")
print(f"Saved to         : cleaned_superstore.csv")
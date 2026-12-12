import pandas as pd

# Load Raw Dataset
df = pd.read_csv("commerce_raw.csv")

# Display First 5 Rows
print("First 5 Rows of Dataset:")
print(df.head())

# Dataset Information
print("\nDataset Information:")
df.info()

# Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# Column Names
print("\nColumn Names:")
print(df.columns)


print("\nMissing Values Report:")
print(df.isnull().sum())

print("\nMissing Values Percentage:")
print((df.isnull().sum() / len(df)) * 100)


# Handle missing numeric values using median

numeric_columns = df.select_dtypes(include=['number']).columns

for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

print("\nMissing values after handling:")
print(df.isnull().sum())

# Handle missing categorical values

categorical_columns = df.select_dtypes(include=['object']).columns

for col in categorical_columns:
    df[col] = df[col].fillna("Unknown")

print("\nMissing values after handling categorical data:")
print(df.isnull().sum())


# Duplicate Records Analysis

print("\nFully Duplicated Rows:")
print(df.duplicated().sum())

print("\nDuplicate Rows Details:")
print(df[df.duplicated(keep=False)])

print("\nRepeated Order IDs:")
print(df[df["Order ID"].duplicated(keep=False)].sort_values("Order ID"))

print("\nOrder ID Duplicate Count:")
print(df["Order ID"].value_counts()[df["Order ID"].value_counts() > 1])

# Remove confirmed fully duplicated rows

df = df.drop_duplicates()

print("\nDuplicates Removed:", 3)
print("Rows After Duplicate Removal:", len(df))

print("\nDuplicate Check After Cleaning:")
print(df.duplicated().sum())


# Data Validation Checks

print("\n--- DATA VALIDATION ---")

# 1. Negative Quantity
print("\nNegative Quantity:")
print(df[df["Quantity"] < 0])

# 2. Zero or Negative Unit Price
print("\nInvalid Unit Price:")
print(df[df["Unit Price"] <= 0])

# 3. Invalid Total Amount
print("\nInvalid Total Amount:")
print(df[df["Total Amount"] < 0])

# 4. Invalid Order Dates
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")

print("\nInvalid Order Dates:")
print(df[df["Order Date"].isnull()])

# 5. Delivery Status Values
print("\nDelivery Status Categories:")
print(df["Delivery Status"].unique())

# 6. Category Values
print("\nProduct Categories:")
print(df["Category"].unique())

# Standardize text columns

for col in df.select_dtypes(include=["object", "string"]).columns:
    df[col] = df[col].str.strip()

# Standardize Category
df["Category"] = df["Category"].str.title()

# Standardize Delivery Status
df["Delivery Status"] = df["Delivery Status"].str.title()

print("\nStandardized Categories:")
print(df["Category"].unique())

print("\nStandardized Delivery Status:")
print(df["Delivery Status"].unique())

# Flag missing order dates
print("\nRecords with Missing Order Dates:")
print(df[df["Order Date"].isnull()])


# Validate Total Amount

df["Calculated Amount"] = df["Quantity"] * df["Unit Price"]

df["Amount Mismatch"] = (
    df["Total Amount"] != df["Calculated Amount"]
)

print("\nAmount Mismatch Records:")
print(df[df["Amount Mismatch"]])

print("\nTotal Mismatch Count:")
print(df["Amount Mismatch"].sum())

# Investigate Amount Mismatches

print("\nMismatch Details:")

print(df.loc[df["Amount Mismatch"], [
    "Order ID",
    "Quantity",
    "Unit Price",
    "Total Amount",
    "Calculated Amount"
]])


# Compare amounts after rounding to 2 decimal places

df["Calculated Amount"] = (
    df["Quantity"] * df["Unit Price"]
).round(2)

df["Total Amount"] = df["Total Amount"].round(2)

df["Amount Mismatch"] = (
    df["Total Amount"] != df["Calculated Amount"]
)

print("\nGenuine Amount Mismatches:")
print(df[df["Amount Mismatch"]][[
    "Order ID",
    "Quantity",
    "Unit Price",
    "Total Amount",
    "Calculated Amount"
]])

print("\nGenuine Mismatch Count:")
print(df["Amount Mismatch"].sum())


# Correct confirmed amount mismatches

df.loc[df["Amount Mismatch"], "Total Amount"] = (
    df.loc[df["Amount Mismatch"], "Calculated Amount"]
)

print("\nAmount Mismatches After Correction:")
print(
    (df["Total Amount"] != df["Calculated Amount"]).sum()
)



# Save Final Cleaned Dataset

# Remove temporary analysis columns
cleaned_df = df.drop(
    columns=["Calculated Amount", "Amount Mismatch"],
    errors="ignore"
)

# Save cleaned data separately
cleaned_df.to_csv("commerce_cleaned.csv", index=False)

print("\nFinal Cleaned Dataset Saved Successfully!")
print("File Name: commerce_cleaned.csv")
print("Total Rows:", len(cleaned_df))
print("Total Columns:", len(cleaned_df.columns))



# Final Dataset Inspection

print("\n--- FINAL DATASET SUMMARY ---")

print("\nDataset Shape:")
print(cleaned_df.shape)

print("\nMissing Values:")
print(cleaned_df.isnull().sum())

print("\nDuplicate Rows:")
print(cleaned_df.duplicated().sum())

print("\nColumn Names:")
print(cleaned_df.columns.tolist())

print("\nData Types:")
print(cleaned_df.dtypes)

print("\nFirst 5 Cleaned Records:")
print(cleaned_df.head())





# Task 1: Data Cleaning Documentation

documentation = """
WEINTERN DATA SCIENCE INTERNSHIP
TASK 1: E-COMMERCE DATASET CLEANING

1. OBJECTIVE
Clean an e-commerce dataset by handling missing values,
detecting duplicates, performing validation checks,
and documenting all cleaning decisions.

2. RAW DATA INSPECTION
Original records: 103
Columns: 11
Dataset: E-commerce orders
Raw file: commerce_raw.csv

3. MISSING VALUE ANALYSIS
Missing values were inspected column by column.
Missing data percentages were calculated.

Numeric columns:
Missing Quantity, Unit Price, and Total Amount values
were filled using median imputation.

Categorical columns:
Missing values were filled with 'Unknown'.

Order Date:
Two invalid or missing dates were retained as NaT.
These records were not deleted because other business
information was still useful.

4. DUPLICATE ANALYSIS
Fully duplicated rows detected: 3
Repeated Order IDs investigated: 3
Confirmed accidental duplicate records removed: 3

Original records: 103
Final records: 100

5. DATA VALIDATION
Negative Quantity: None found
Zero or Negative Unit Price: None found
Negative Total Amount: None found
Invalid Order Dates: 2
Category spelling inconsistencies: Standardized
Delivery Status inconsistencies: Standardized

6. AMOUNT CONSISTENCY
Initial amount mismatches: 12
Rounding differences excluded: 8
Genuine mismatches: 4
Confirmed mismatches corrected using:
Quantity * Unit Price

Final amount mismatches: 0

7. CLEANING DECISIONS
Numeric missing values were handled using median.
Categorical missing values were replaced with Unknown.
Confirmed fully duplicated rows were removed.
Repeated order IDs were investigated before deletion.
Category and Delivery Status text was standardized.
Invalid dates were retained and documented.
Amount mismatches were corrected using the stated
dataset calculation assumption.

8. FINAL DATASET
File: commerce_cleaned.csv
Rows: 100
Columns: 11
Duplicate Rows: 0
Missing Order Dates: 2
Other Missing Values: 0

9. FILE MANAGEMENT
Raw dataset retained unchanged:
commerce_raw.csv

Cleaned dataset saved separately:
commerce_cleaned.csv

10. CONCLUSION
The dataset was cleaned and validated successfully.
Cleaning decisions and assumptions were documented.
The final dataset is ready for further sales analysis.
"""

with open("Task1_Documentation.txt", "w", encoding="utf-8") as file:
    file.write(documentation)

print("\nTask 1 Documentation Created Successfully!")
print("File: Task1_Documentation.txt")
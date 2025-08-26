# merge_and_clean.py

import pandas as pd

# --- Sample DataFrames ---
df_orders = pd.DataFrame({
    'OrderID': [1, 2, 3, 4, 5],
    'CustomerID': ['C001', 'C002', 'C003', 'C004', 'C005'],
    'Amount': [250, 450, None, 150, 300]
})

df_customers = pd.DataFrame({
    'CustomerID': ['C001', 'C002', 'C003', 'C006'],
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'City': ['Beirut', 'Tripoli', None, 'Saida']
})

# --- Basic Data Cleaning ---
# Fill missing Amount with 0
df_orders['Amount'].fillna(0, inplace=True)

# Fill missing City with 'Unknown'
df_customers['City'].fillna('Unknown', inplace=True)

# --- Merge ---
# Left join so all orders are kept, even if no matching customer
merged_df = pd.merge(df_orders, df_customers, on='CustomerID', how='left')

# --- Show Results ---
print("\nMerged Orders & Customers:")
print(merged_df)

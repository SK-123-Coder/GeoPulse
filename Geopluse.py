
import pandas as pd

# Load original CSV
df = pd.read_csv("retail_data.csv")

# 1. Check dataset information
print("Shape:", df.shape)
print(df.info())

# 2. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Check duplicate rows
print("\nDuplicates:", df.duplicated().sum())

# 4. Remove duplicate rows
df = df.drop_duplicates()

# 5. Convert date columns
date_columns = [
    "transaction_date",
    "last_purchase_date",
    "product_manufacture_date",
    "product_expiry_date",
    "promotion_start_date",
    "promotion_end_date"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")

# 6. Remove rows with missing customer IDs
df = df.dropna(subset=["customer_id"])

# 7. Export cleaned dataset
df.to_csv("Geopluse_Cleaned.csv", index=False)

print("\nCleaning completed!")
print("Final Shape:", df.shape)

import pandas as pd
import os

# Step 1: Import dataset
df = pd.read_csv("Dataset/Dataset.csv")

print("Original Dataset:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

# Step 2: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Handle missing values
for col in df.columns:
    if df[col].isnull().any():
        if df[col].dtype == "object":
            df[col] = df[col].fillna("Unknown")
        else:
            df[col] = df[col].fillna(df[col].median())

# Step 3: Remove duplicate records
df = df.drop_duplicates()

print("\nDuplicates after cleaning:")
print(df.duplicated().sum())

# Step 4: Standardize columns
text_columns = [
    "type", "title", "director",
    "country", "rating", "duration", "listed_in"
]

for col in text_columns:
    df[col] = df[col].str.strip()

df["type"] = df["type"].str.title()
df["country"] = df["country"].str.title()
df["rating"] = df["rating"].str.upper()

# Step 5: Export cleaned dataset
os.makedirs("Output", exist_ok=True)

df.to_csv("Output/netflix_cleaned.csv", index=False)

print("\nData Cleaning Completed Successfully!")
print("Cleaned Dataset Shape:", df.shape)

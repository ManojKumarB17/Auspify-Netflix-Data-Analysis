
import pandas as pd
import matplotlib.pyplot as plt
import os

# Step 1: Load cleaned dataset
df = pd.read_csv("Output/netflix_cleaned.csv")

# Extract country information
df["country"] = df["country"].fillna("Unknown")

# Split multiple countries into separate rows
df["country"] = df["country"].astype(str).str.split(",")

# Explode country column
country_df = df.explode("country")

# Remove extra spaces
country_df["country"] = country_df["country"].str.strip()

# Remove empty and Unknown countries
country_df = country_df[
    (country_df["country"] != "") &
    (country_df["country"].str.lower() != "unknown")
]

# Step 2: Calculate content count by country
country_count = country_df["country"].value_counts()

print("Top 10 Countries by Netflix Content:")
print(country_count.head(10))

# Step 3: Identify top 10 countries
top_10 = country_count.head(10)

# Step 4: Create output folder
os.makedirs("Output", exist_ok=True)

# Create bar chart
plt.figure(figsize=(12, 6))

top_10.sort_values().plot(
    kind="barh",
    color="skyblue"
)

plt.title("Top 10 Countries by Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()

plt.savefig("Output/top_10_countries.png")
plt.show()

# Create ranking report
ranking = country_count.reset_index()
ranking.columns = ["Country", "Content_Count"]
ranking.insert(0, "Rank", range(1, len(ranking) + 1))

ranking.to_csv(
    "Output/country_ranking.csv",
    index=False
)

# Step 5: Business insights
print("\nCountry-Wise Business Insights")

print("Total Countries:", country_count.count())

print("Top Producing Country:", country_count.index[0])

print("Number of Titles:", country_count.iloc[0])

print("\nCountry Analysis Completed Successfully!")

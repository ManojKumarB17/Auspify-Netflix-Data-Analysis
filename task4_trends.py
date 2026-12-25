
import pandas as pd
import matplotlib.pyplot as plt
import os

# Step 1: Load cleaned dataset
df = pd.read_csv("Output/netflix_cleaned.csv")

# Convert release_year into numeric format
df["release_year"] = pd.to_numeric(
    df["release_year"],
    errors="coerce"
)

# Remove records with missing release year
df = df.dropna(subset=["release_year"])

# Step 2: Calculate yearly content releases
yearly_content = df.groupby(
    "release_year"
)["show_id"].count()

yearly_content = yearly_content.sort_index()

print("Yearly Netflix Content Releases:")
print(yearly_content)

# Step 3: Identify highest content release year
highest_year = yearly_content.idxmax()
highest_count = yearly_content.max()

print("\nHighest Content Release Year:", highest_year)
print("Number of Titles:", highest_count)

# Step 4: Create output folder
os.makedirs("Output", exist_ok=True)

# Create line chart
plt.figure(figsize=(12, 6))

plt.plot(
    yearly_content.index,
    yearly_content.values,
    marker="o",
    linewidth=2
)

plt.title("Netflix Content Releases by Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.grid(True)
plt.tight_layout()

plt.savefig("Output/yearly_trend.png")
plt.show()

# Save yearly report
yearly_report = yearly_content.reset_index()

yearly_report.columns = [
    "Release_Year",
    "Total_Content"
]

yearly_report.to_csv(
    "Output/yearly_trend_report.csv",
    index=False
)

# Step 5: Business insights
print("\nBusiness Insights")

print("Total Years Analyzed:", len(yearly_content))
print("Highest Release Year:", highest_year)
print("Maximum Titles Released:", highest_count)

print("\nTrend Analysis Completed Successfully!")

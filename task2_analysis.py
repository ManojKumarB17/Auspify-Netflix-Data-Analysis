
import pandas as pd
import matplotlib.pyplot as plt
import os

# Step 1: Load cleaned dataset
df = pd.read_csv("Output/netflix_cleaned.csv")

# Step 2: Calculate Movies and TV Shows
content_count = df["type"].value_counts()

print("Netflix Content Distribution:")
print(content_count)

# Step 3: Calculate percentages
percentage = df["type"].value_counts(normalize=True) * 100

print("\nContent Percentage:")
print(percentage.round(2))

# Step 4: Create output folder
os.makedirs("Output", exist_ok=True)

# Bar Chart
plt.figure(figsize=(8, 5))
content_count.plot(kind="bar", color=["skyblue", "orange"])

plt.title("Netflix Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("Output/content_bar_chart.png")
plt.show()

# Pie Chart
plt.figure(figsize=(7, 7))
content_count.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Netflix Content Distribution")
plt.ylabel("")
plt.tight_layout()

plt.savefig("Output/content_pie_chart.png")
plt.show()

# Step 5: Summary
print("\nKey Findings:")
print("Total Netflix Titles:", len(df))
print("Movies:", content_count.get("Movie", 0))
print("TV Shows:", content_count.get("Tv Show", 0))

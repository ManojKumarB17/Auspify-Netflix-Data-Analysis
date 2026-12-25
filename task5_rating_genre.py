
import pandas as pd
import plotly.express as px
import os

# Step 1: Load cleaned dataset
df = pd.read_csv("Output/netflix_cleaned.csv")

os.makedirs("Output", exist_ok=True)

# Step 2: Analyze rating categories
rating_count = df["rating"].fillna("Unknown").value_counts()

print("\n1. CONTENT RATING DISTRIBUTION")
print(rating_count)

rating_count.to_csv("Output/rating_distribution.csv")

# Interactive rating chart
fig1 = px.bar(
    x=rating_count.index,
    y=rating_count.values,
    title="Netflix Content Rating Distribution",
    labels={"x": "Rating", "y": "Number of Titles"}
)

fig1.write_html("Output/rating_distribution.html")
fig1.show()

# Step 3: Analyze most common genres
genre_df = df[["show_id", "listed_in"]].copy()

genre_df["listed_in"] = (
    genre_df["listed_in"]
    .fillna("Unknown")
    .astype(str)
    .str.split(",")
)

genre_df = genre_df.explode("listed_in")

genre_df["listed_in"] = genre_df["listed_in"].str.strip()

genre_count = genre_df["listed_in"].value_counts()

top_genres = genre_count.head(10)

print("\n2. TOP 10 NETFLIX GENRES")
print(top_genres)

genre_count.to_csv("Output/genre_distribution.csv")

# Interactive genre chart
fig2 = px.bar(
    x=top_genres.values,
    y=top_genres.index,
    orientation="h",
    title="Top 10 Netflix Genres",
    labels={"x": "Number of Titles", "y": "Genre"}
)

fig2.write_html("Output/top_genres.html")
fig2.show()

# Step 4: Compare ratings across content types
df["type"] = df["type"].replace({
    "Tv Show": "TV Show",
    "TV show": "TV Show"
})

rating_comparison = pd.crosstab(
    df["rating"].fillna("Unknown"),
    df["type"]
)

print("\n3. RATING COMPARISON BY CONTENT TYPE")
print(rating_comparison)

rating_comparison.to_csv(
    "Output/rating_type_comparison.csv"
)

# Interactive comparison chart
fig3 = px.imshow(
    rating_comparison,
    text_auto=True,
    aspect="auto",
    title="Content Ratings: Movies vs TV Shows",
    labels=dict(
        x="Content Type",
        y="Rating",
        color="Number of Titles"
    )
)

fig3.write_html("Output/rating_comparison.html")
fig3.show()

# Step 5: Audience insights
print("\n4. AUDIENCE INSIGHTS")

print("Most Common Rating:", rating_count.index[0])

print("Most Common Genre:", genre_count.index[0])

print(
    "Most Popular Content Type:",
    df["type"].value_counts().index[0]
)

print("\nTask 5 Completed Successfully!")

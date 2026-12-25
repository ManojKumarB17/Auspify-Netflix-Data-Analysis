
import pandas as pd
import plotly.express as px
import os

# ==================================
# STEP 1: LOAD DATASET
# ==================================

df = pd.read_csv("Output/netflix_cleaned.csv")

os.makedirs("Output", exist_ok=True)

print("NETFLIX BUSINESS INSIGHTS REPORT")
print("=" * 40)

# ==================================
# STEP 2: EXPLORATORY DATA ANALYSIS
# ==================================

print("\nDATASET OVERVIEW")

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print("\nColumn Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

# ==================================
# STEP 3: BUSINESS KPIs
# ==================================

total_titles = len(df)

type_count = df["type"].value_counts()

movies = type_count.get("Movie", 0)
tv_shows = type_count.get("Tv Show", 0)

movie_percentage = round(
    (movies / total_titles) * 100, 2
)

tv_percentage = round(
    (tv_shows / total_titles) * 100, 2
)

print("\nBUSINESS KPIs")
print("Total Titles:", total_titles)
print("Movies:", movies)
print("TV Shows:", tv_shows)
print("Movies Percentage:", movie_percentage)
print("TV Shows Percentage:", tv_percentage)

# ==================================
# STEP 4: GENRE ANALYSIS
# ==================================

genre_df = df["listed_in"].dropna().astype(str).str.split(",")

genre_df = genre_df.explode().str.strip()

genre_count = genre_df.value_counts()

top_genres = genre_count.head(10)

print("\nTOP 10 GENRES")
print(top_genres)

# ==================================
# STEP 5: COUNTRY ANALYSIS
# ==================================

country_df = df["country"].dropna().astype(str).str.split(",")

country_df = country_df.explode().str.strip()

country_df = country_df[
    (country_df != "") &
    (country_df.str.lower() != "unknown")
]

country_count = country_df.value_counts()

top_countries = country_count.head(10)

print("\nTOP 10 COUNTRIES")
print(top_countries)

# ==================================
# STEP 6: YEARLY TREND ANALYSIS
# ==================================

df["release_year"] = pd.to_numeric(
    df["release_year"],
    errors="coerce"
)

yearly_count = (
    df.dropna(subset=["release_year"])
    .groupby("release_year")
    .size()
    .sort_index()
)

highest_year = yearly_count.idxmax()
highest_year_count = yearly_count.max()

print("\nYEARLY TREND")
print("Highest Release Year:", highest_year)
print("Number of Titles:", highest_year_count)

# ==================================
# STEP 7: RATING ANALYSIS
# ==================================

rating_count = df["rating"].fillna("Unknown").value_counts()

print("\nTOP RATINGS")
print(rating_count.head(10))

# ==================================
# STEP 8: CREATE INTERACTIVE CHARTS
# ==================================

fig1 = px.pie(
    names=type_count.index,
    values=type_count.values,
    title="Movies vs TV Shows"
)

fig2 = px.bar(
    x=top_genres.values,
    y=top_genres.index,
    orientation="h",
    title="Top 10 Netflix Genres",
    labels={"x": "Titles", "y": "Genre"}
)

fig3 = px.bar(
    x=top_countries.values,
    y=top_countries.index,
    orientation="h",
    title="Top 10 Content Producing Countries",
    labels={"x": "Titles", "y": "Country"}
)

fig4 = px.line(
    x=yearly_count.index,
    y=yearly_count.values,
    markers=True,
    title="Netflix Content Release Trends",
    labels={"x": "Release Year", "y": "Number of Titles"}
)

fig5 = px.bar(
    x=rating_count.index,
    y=rating_count.values,
    title="Netflix Rating Distribution",
    labels={"x": "Rating", "y": "Number of Titles"}
)

# Save individual charts
fig1.write_html("Output/business_content_type.html")
fig2.write_html("Output/business_genres.html")
fig3.write_html("Output/business_countries.html")
fig4.write_html("Output/business_yearly_trend.html")
fig5.write_html("Output/business_ratings.html")

# ==================================
# STEP 9: CREATE EXECUTIVE DASHBOARD
# ==================================

charts = [
    fig1, fig2, fig3, fig4, fig5
]

chart_html = ""

for i, fig in enumerate(charts):
    chart_html += fig.to_html(
        full_html=False,
        include_plotlyjs="cdn" if i == 0 else False
    )

dashboard = f"""
<html>
<head>
<title>Netflix Business Insights Dashboard</title>

<style>
body {{
    font-family: Arial, sans-serif;
    background-color: #f4f6f9;
    margin: 25px;
}}

h1 {{
    text-align: center;
    color: #b20710;
}}

.cards {{
    display: flex;
    gap: 15px;
    justify-content: center;
    flex-wrap: wrap;
}}

.card {{
    background: white;
    padding: 20px;
    border-radius: 10px;
    text-align: center;
    min-width: 150px;
    box-shadow: 0 2px 8px #ccc;
}}

.value {{
    font-size: 28px;
    font-weight: bold;
    color: #b20710;
}}

.charts {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 15px;
}}

.chart {{
    background: white;
    border-radius: 10px;
    padding: 10px;
    overflow: hidden;
}}

@media(max-width: 750px) {{
    .charts {{
        grid-template-columns: 1fr;
    }}
}}
</style>
</head>

<body>

<h1>NETFLIX BUSINESS INSIGHTS DASHBOARD</h1>

<div class="cards">

<div class="card">
<h3>Total Titles</h3>
<div class="value">{total_titles:,}</div>
</div>

<div class="card">
<h3>Movies</h3>
<div class="value">{movies:,}</div>
</div>

<div class="card">
<h3>TV Shows</h3>
<div class="value">{tv_shows:,}</div>
</div>

<div class="card">
<h3>Movie Share</h3>
<div class="value">{movie_percentage}%</div>
</div>

</div>

<h2>Business Analysis</h2>

<div class="charts">
"""

for i, fig in enumerate(charts):
    dashboard += '<div class="chart">'
    dashboard += fig.to_html(
        full_html=False,
        include_plotlyjs="cdn" if i == 0 else False
    )
    dashboard += '</div>'

dashboard += """
</div>
</body>
</html>
"""

with open(
    "Output/netflix_business_dashboard.html",
    "w",
    encoding="utf-8"
) as file:
    file.write(dashboard)

# ==================================
# STEP 10: GENERATE BUSINESS INSIGHTS
# ==================================

insights = f"""
NETFLIX BUSINESS INSIGHTS REPORT

1. DATASET OVERVIEW
Total Titles: {total_titles}
Total Columns: {df.shape[1]}

2. CONTENT TYPE ANALYSIS
Movies: {movies}
TV Shows: {tv_shows}
Movie Share: {movie_percentage}%
TV Show Share: {tv_percentage}%

3. GENRE ANALYSIS
Most Common Genre: {genre_count.index[0]}

4. COUNTRY ANALYSIS
Top Content Producing Country: {country_count.index[0]}

5. RELEASE YEAR ANALYSIS
Highest Release Year: {highest_year}
Number of Titles: {highest_year_count}

6. RATING ANALYSIS
Most Common Rating: {rating_count.index[0]}

7. CONCLUSION
The analysis identifies content distribution,
genre representation, country contribution,
release-year patterns and rating categories.

These findings can support content catalogue
planning and further business investigation.
"""

with open(
    "Output/netflix_business_insights.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(insights)

# ==================================
# STEP 11: EXPORT ANALYSIS TABLES
# ==================================

df.describe(include="all").to_csv(
    "Output/eda_summary.csv"
)

print("\n" + "=" * 40)
print("TASK 6 COMPLETED SUCCESSFULLY!")
print("Dashboard: Output/netflix_business_dashboard.html")
print("Report: Output/netflix_business_insights.txt")
print("=" * 40)

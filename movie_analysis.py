'''
Nathan Ball
IS 303 - A06

Movie Ratings Program
I chose the movie ratings dataset because I thought it would be more fun than weather data... This program looks at movie
ratings by genre, whether people recommend the movies, and how budget connects in ratings if a budget column exists in the data.

Inputs:
movie_ratings.csv: movie rating data with columns like movie_title, genre, release_year, reviewer_id, rating_1_5, times_watched, would_recommend, and platform.

Processes:
- load_data(): reads the csv file with pandas and prints the row and column count
- clean_data(): removes rows with missing important values, converts number
  columns, and standardizes text columns
- validate_data(): uses assert statements to make sure the cleaned data is usable
- analyze_data(): uses groupby to summarize ratings by genre and other patterns
- create_chart(): makes and saves a bar chart of average rating by genre

Outputs:
- printed tables showing average movie rating by genre, recommendation rate by genre, and ratings over time
- a saved chart file called avg_rating_by_genre.png
'''

import pandas as pd
import matplotlib.pyplot as plt


# Added this for fun haha, these are my top 3 movies. I created rows for them in the csv as well.
my_favorite_movies = [
    "Baby Driver",
    "Project Hail Mary",
    "The Game"
]


def load_data(filepath):
    """Load the movie ratings CSV file."""
    df = pd.read_csv(filepath)
    print(f"Loaded {len(df)} rows and {len(df.columns)} columns from {filepath}")
    print("\nFirst 5 rows:")
    print(df.head())
    return df


def clean_data(df):
    """Clean the movie data so it is ready for analysis."""
    df = df.copy()

    # Standardize text columns so values like action/ACTION become Action.
    df["movie_title"] = df["movie_title"].str.strip().str.title()
    df["genre"] = df["genre"].str.strip().str.title()
    df["platform"] = df["platform"].str.strip().str.title()
    df["would_recommend"] = df["would_recommend"].str.strip().str.title()

    # Convert columns that should be numbers. Bad values become NaN.
    df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce")
    df["rating_1_5"] = pd.to_numeric(df["rating_1_5"], errors="coerce")
    df["times_watched"] = pd.to_numeric(df["times_watched"], errors="coerce")

    # Drop rows that are missing the key values I need for this assignment.
    df = df.dropna(subset=["movie_title", "genre", "release_year", "rating_1_5", "times_watched"])

    # Filter out rows that do not make sense for this dataset.
    df = df[(df["rating_1_5"] >= 1) & (df["rating_1_5"] <= 5)]
    df = df[df["times_watched"] > 0]

    # Convert release year to int after removing bad rows.
    df["release_year"] = df["release_year"].astype(int)

    print(f"\nAfter cleaning, I have {len(df)} usable rows left.")
    return df


def validate_data(df):
    """Use assert statements to check that the data is clean enough."""
    assert df["rating_1_5"].notna().all(), "There are still missing ratings."
    assert df["release_year"].notna().all(), "There are still missing release years."
    assert ((df["rating_1_5"] >= 1) & (df["rating_1_5"] <= 5)).all(), "Ratings should be from 1 to 5."
    assert (df["times_watched"] > 0).all(), "Times watched should be positive."
    print("\nValidation checks passed.")


def analyze_data(df):
    """Analyze the movie data with groupby."""
    avg_rating_by_genre = df.groupby("genre")["rating_1_5"].mean().sort_values(ascending=False)

    genre_counts = df.groupby("genre")["movie_title"].count().sort_values(ascending=False)

    recommend_rate = df.groupby("genre")["would_recommend"].apply(
        lambda answers: (answers == "Yes").mean() * 100
    ).sort_values(ascending=False)

    ratings_by_year = df.groupby("release_year")["rating_1_5"].mean().sort_index()

    print("\n=== Average Rating by Genre ===")
    print(avg_rating_by_genre.round(2))

    print("\n=== Number of Ratings by Genre ===")
    print(genre_counts)

    print("\n=== Recommendation Rate by Genre ===")
    print(recommend_rate.round(1).astype(str) + "%")

    print("\n=== Average Rating by Release Year ===")
    print(ratings_by_year.round(2))

    print("\n=== My Favorite Movies Found in the Dataset ===")
    favorite_rows = df[df["movie_title"].isin([movie.title() for movie in my_favorite_movies])]
    if len(favorite_rows) > 0:
        print(favorite_rows[["movie_title", "genre", "release_year", "rating_1_5", "platform"]])
    else:
        print("None of my favorite movies were found in this dataset.")

    return avg_rating_by_genre, recommend_rate, ratings_by_year


def create_chart(avg_rating_by_genre):
    """Create a bar chart showing average rating by genre."""
    avg_rating_by_genre.plot(kind="bar")
    plt.title("Average Movie Rating by Genre")
    plt.xlabel("Genre")
    plt.ylabel("Average Rating (1 to 5)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("avg_rating_by_genre.png")
    print("\nChart saved as avg_rating_by_genre.png")


def main():
    """Run the full movie ratings analysis pipeline."""
    df = load_data("movie_ratings.csv")
    clean_df = clean_data(df)
    validate_data(clean_df)
    avg_rating_by_genre, recommend_rate, ratings_by_year = analyze_data(clean_df)
    create_chart(avg_rating_by_genre)


if __name__ == "__main__":
    main()

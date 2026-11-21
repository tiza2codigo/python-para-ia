def movie_card(title, year, rating=0.0, *genres, **extra):
    """Print a movie's info card."""
    print(f"{title} ({year}) · rated {rating}")
    print("  genres:", genres)
    print("  extra:", extra)


movie_card("Red Tide", 2023)
movie_card("Silent Orbit", 2024, 8.4,
           "sci-fi", "drama",
           duration=128, seen=True)
movie_card("Red Tide", 2023, "drama")
movie_card("Red Tide", 2023, 9.0, "drama")

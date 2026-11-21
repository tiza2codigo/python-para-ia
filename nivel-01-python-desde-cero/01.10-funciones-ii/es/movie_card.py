def movie_card(title, year, rating=0.0, *genres, **extra):
    """Imprime la ficha de una película."""
    print(f"{title} ({year}) · nota {rating}")
    print("  géneros:", genres)
    print("  extra:", extra)


movie_card("Marea roja", 2023)
movie_card("Órbita silenciosa", 2024, 8.4,
           "ciencia ficción", "drama",
           duration=128, seen=True)
movie_card("Marea roja", 2023, "drama")
movie_card("Marea roja", 2023, 9.0, "drama")

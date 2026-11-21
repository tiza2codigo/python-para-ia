from cinebot import ml

print(f"Rating: R² {ml.train_rating_model():.3f}")
print(f"Leo: accuracy {ml.train_like_model():.3f}")

movie = {"duration_min": 118, "year": 2026, "budget_musd": 40.0,
         "genre": "Sci-Fi", "country": "United States"}
for director in ["Emma Martínez", "Lukas Becker"]:
    movie["director"] = director
    print(f"{director}: {ml.predict_rating(movie):.1f}")

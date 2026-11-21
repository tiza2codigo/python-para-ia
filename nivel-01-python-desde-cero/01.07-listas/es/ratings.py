# Notas de las películas que vi este mes
ratings = [7.5, 9.0, 6.5, 8.0, 9.5]
print("Mejor:", max(ratings))
print("Peor:", min(ratings))
print("Media:", sum(ratings) / len(ratings))
top3 = sorted(ratings, reverse=True)[:3]
print("Top 3:", top3)
print(ratings)

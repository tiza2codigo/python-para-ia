# Ratings of the movies I watched this month
ratings = [7.5, 9.0, 6.5, 8.0, 9.5]
print("Best:", max(ratings))
print("Worst:", min(ratings))
print("Average:", sum(ratings) / len(ratings))
top3 = sorted(ratings, reverse=True)[:3]
print("Top 3:", top3)
print(ratings)

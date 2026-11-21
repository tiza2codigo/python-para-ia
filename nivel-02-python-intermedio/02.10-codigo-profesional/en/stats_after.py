def average_rating(movies):
    if len(movies) == 0:
        return None
    total = 0
    for movie in movies:
        total += movie.rating
    return total / len(movies)

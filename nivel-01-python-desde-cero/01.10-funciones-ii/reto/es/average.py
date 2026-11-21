def average(*ratings: float) -> float:
    """Devuelve la media de las notas, o 0 si no hay ninguna."""
    if not ratings:
        return 0.0
    return sum(ratings) / len(ratings)


print(average())
print(average(8.5))
print(average(9.0, 7.0, 8.0))

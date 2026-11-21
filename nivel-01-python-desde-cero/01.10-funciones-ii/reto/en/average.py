def average(*ratings: float) -> float:
    """Return the average rating, or 0 if there are none."""
    if not ratings:
        return 0.0
    return sum(ratings) / len(ratings)


print(average())
print(average(8.5))
print(average(9.0, 7.0, 8.0))

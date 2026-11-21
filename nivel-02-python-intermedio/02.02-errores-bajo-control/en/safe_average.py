def safe_average(ratings):
    if not ratings:
        return None
    return sum(ratings) / len(ratings)

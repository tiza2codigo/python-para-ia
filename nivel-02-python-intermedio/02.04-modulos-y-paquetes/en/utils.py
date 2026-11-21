def format_duration(minutes: int) -> str:
    """Turn minutes into text like 1 h 52 min."""
    hours = minutes // 60
    rest = minutes % 60
    return f"{hours} h {rest} min"


def average(*ratings: float) -> float:
    """Return the average rating, or 0 if there are none."""
    if not ratings:
        return 0.0
    return sum(ratings) / len(ratings)


if __name__ == "__main__":
    print("Test:", format_duration(112))
    print("Test:", average(7, 9, 8))

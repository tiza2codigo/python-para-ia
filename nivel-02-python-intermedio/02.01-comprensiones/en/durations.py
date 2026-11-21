def format_duration(minutes: int) -> str:
    """Turn minutes into text like 1 h 52 min."""
    hours = minutes // 60
    rest = minutes % 60
    return f"{hours} h {rest} min"


durations = [112, 95, 136, 88, 105]
long_movies = [format_duration(mins) for mins in durations if mins > 100]
print(long_movies)

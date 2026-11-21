def tip(total: float, percent: float = 10) -> float:
    """Work out the tip on a bill.

    percent is the tip rate; 10 if you leave it out.
    """
    return total * percent / 100


def format_duration(minutes: int) -> str:
    """Turn minutes into text like 1 h 52 min."""
    hours = minutes // 60
    rest = minutes % 60
    return f"{hours} h {rest} min"


print(tip(40))
print(tip(40, 15))
print(tip(percent=20, total=40))
print(format_duration(112))
help(tip)

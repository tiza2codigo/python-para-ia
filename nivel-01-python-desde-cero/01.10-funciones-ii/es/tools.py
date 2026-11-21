def tip(total: float, percent: float = 10) -> float:
    """Calcula la propina de una cuenta.

    percent es el porcentaje; si no lo das, el 10.
    """
    return total * percent / 100


def format_duration(minutes: int) -> str:
    """Convierte minutos en un texto como 1 h 52 min."""
    hours = minutes // 60
    rest = minutes % 60
    return f"{hours} h {rest} min"


print(tip(40))
print(tip(40, 15))
print(tip(percent=20, total=40))
print(format_duration(112))
help(tip)

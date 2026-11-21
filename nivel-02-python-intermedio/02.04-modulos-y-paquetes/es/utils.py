def format_duration(minutes: int) -> str:
    """Pasa minutos a un texto como 1 h 52 min."""
    hours = minutes // 60
    rest = minutes % 60
    return f"{hours} h {rest} min"


def average(*ratings: float) -> float:
    """Devuelve la media de las notas, o 0 si no hay ninguna."""
    if not ratings:
        return 0.0
    return sum(ratings) / len(ratings)


if __name__ == "__main__":
    print("Prueba:", format_duration(112))
    print("Prueba:", average(7, 9, 8))

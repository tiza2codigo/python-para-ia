def check_rating(rating):
    if rating < 0 or rating > 10:
        raise ValueError("La nota debe ir del 0 al 10")
    return rating

check_rating(15)

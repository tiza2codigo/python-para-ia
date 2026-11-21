def check_rating(rating):
    if rating < 0 or rating > 10:
        raise ValueError("Rating must be between 0 and 10")
    return rating

check_rating(15)

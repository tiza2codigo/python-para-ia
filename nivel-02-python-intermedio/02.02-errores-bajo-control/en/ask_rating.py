def ask_rating():
    while True:
        text = input("Rating (0-10): ")
        try:
            rating = float(text)
            if rating < 0 or rating > 10:
                raise ValueError("out of range")
            return rating
        except ValueError:
            print("Not valid. Enter a number from 0 to 10.")

rating = ask_rating()
print("Rating saved:", rating)

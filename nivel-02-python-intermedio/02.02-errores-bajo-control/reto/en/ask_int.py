def ask_int(prompt, low, high):
    if low > high:
        raise ValueError("low can't be greater than high")
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Please type a whole number.")
        else:
            if low <= number <= high:
                return number
            print(f"It has to be between {low} and {high}.")


rating = ask_int("Rating from 1 to 10: ", 1, 10)
print("Your rating:", rating)

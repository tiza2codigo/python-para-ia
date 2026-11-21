text = input("Rating: ")
try:
    rating = float(text)
except ValueError:
    print("That's not a number.")
else:
    print("Rating saved:", rating)
finally:
    print("Question done.")

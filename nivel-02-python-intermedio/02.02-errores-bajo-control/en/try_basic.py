text = input("Rating: ")
try:
    rating = float(text)
    print("Rating saved:", rating)
except ValueError:
    print("That's not a number.")
print("The program keeps going.")

text = input("Rating: ")
try:
    rating = flot(text)
except:
    print("That's not a number.")

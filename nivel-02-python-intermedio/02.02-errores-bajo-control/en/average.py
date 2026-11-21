total = 0
count = 0
while True:
    text = input("Rating (or done): ")
    if text == "done":
        break
    try:
        total += float(text)
        count += 1
    except ValueError:
        print("That's not a number. Try again.")
    print("You didn't enter any ratings.")

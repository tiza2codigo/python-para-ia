total = 0
count = 0
while True:
    text = input("Rating (or done): ")
    if text == "done":
        break
    total += float(text)
    count += 1
if count > 0:
    print(f"Ratings: {count}. Average: {round(total / count, 1)}")
else:
    print("You didn't enter any ratings.")

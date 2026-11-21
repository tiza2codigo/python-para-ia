total = 0
count = 0
while True:
    text = input("Nota (o fin): ")
    if text == "fin":
        break
    total += float(text)
    count += 1
if count > 0:
    print(f"Notas: {count}. Media: {round(total / count, 1)}")
else:
    print("No has metido ninguna nota.")

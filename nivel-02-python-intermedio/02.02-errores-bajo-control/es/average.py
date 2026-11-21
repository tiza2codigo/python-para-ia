total = 0
count = 0
while True:
    text = input("Nota (o fin): ")
    if text == "fin":
        break
    try:
        total += float(text)
        count += 1
    except ValueError:
        print("Eso no es un número. Prueba otra vez.")
    print("No has metido ninguna nota.")

def ask_int(prompt, low, high):
    if low > high:
        raise ValueError("low no puede ser mayor que high")
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Escribe un número entero.")
        else:
            if low <= number <= high:
                return number
            print(f"Tiene que estar entre {low} y {high}.")


rating = ask_int("Nota del 1 al 10: ", 1, 10)
print("Tu nota:", rating)

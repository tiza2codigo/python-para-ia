def ask_rating():
    while True:
        text = input("Nota (0-10): ")
        try:
            rating = float(text)
            if rating < 0 or rating > 10:
                raise ValueError("fuera de rango")
            return rating
        except ValueError:
            print("Eso no vale. Escribe un número del 0 al 10.")

rating = ask_rating()
print("Nota guardada:", rating)

text = input("Nota: ")
try:
    rating = float(text)
    print("Nota guardada:", rating)
except ValueError:
    print("Eso no es un número.")
print("El programa sigue.")

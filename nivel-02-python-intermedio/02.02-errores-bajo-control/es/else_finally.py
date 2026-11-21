text = input("Nota: ")
try:
    rating = float(text)
except ValueError:
    print("Eso no es un número.")
else:
    print("Nota guardada:", rating)
finally:
    print("Pregunta terminada.")

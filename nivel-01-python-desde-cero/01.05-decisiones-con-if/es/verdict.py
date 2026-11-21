rating = float(input("Nota de la película: "))

if rating >= 9:
    print("Obra maestra")
elif rating >= 7:
    print("Muy buena")
elif rating >= 5:
    print("Aprobada")
else:
    print("Mejor otra")

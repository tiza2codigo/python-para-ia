# Entradas de cine
price = float(input("Precio de la entrada: "))
people = int(input("¿Cuántas personas vais? "))
total = price * people
print("Total:", total)
print("Descuento de grupo:", people >= 4)

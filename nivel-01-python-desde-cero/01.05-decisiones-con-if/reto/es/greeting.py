hour = int(input("¿Qué hora es? (0-23): "))

if hour < 0 or hour > 23:
    print("Esa hora no existe")
elif hour >= 6 and hour <= 13:
    print("¡Buenos días!")
elif hour >= 14 and hour <= 20:
    print("¡Buenas tardes!")
else:
    print("¡Buenas noches!")

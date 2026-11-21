# Recomendador por edad (calificaciones de España)
age = int(input("¿Cuántos años tienes? "))

if age < 0 or age > 120:
    print("Esa edad no parece real.")
elif age >= 18:
    print("Puedes verlas todas, también las de +18.")
elif age >= 16:
    print("Todos los públicos, +7, +12 y +16.")
elif age >= 12:
    print("Todos los públicos, +7 y +12.")
elif age >= 7:
    print("Todos los públicos y +7.")
else:
    print("Solo las de todos los públicos.")

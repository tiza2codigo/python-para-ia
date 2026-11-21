import random

secret = random.randint(1, 100)
tries = 0
print("He pensado un número del 1 al 100.")

while True:
    guess = int(input("Tu número: "))
    tries += 1
    if guess < secret:
        print("Más alto")
    elif guess > secret:
        print("Más bajo")
    else:
        print(f"¡Acertaste en {tries} intentos!")
        break

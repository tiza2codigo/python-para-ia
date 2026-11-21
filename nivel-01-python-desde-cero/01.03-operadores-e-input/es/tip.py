# Calculadora de propinas
total = float(input("Total de la cuenta: "))
percent = float(input("Propina en %: "))
tip = total * percent / 100
print("Propina:", round(tip, 2))
print("Total con propina:", round(total + tip, 2))

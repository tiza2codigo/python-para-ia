# Tip calculator
total = float(input("Bill total: "))
percent = float(input("Tip %: "))
tip = total * percent / 100
print("Tip:", round(tip, 2))
print("Total with tip:", round(total + tip, 2))

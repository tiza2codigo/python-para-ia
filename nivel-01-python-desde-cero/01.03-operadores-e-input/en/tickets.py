# Movie tickets
price = float(input("Ticket price: "))
people = int(input("How many people are going? "))
total = price * people
print("Total:", total)
print("Group discount:", people >= 4)

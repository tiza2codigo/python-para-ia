# Movie picker by age (US ratings)
age = int(input("How old are you? "))

if age < 0 or age > 120:
    print("That doesn't look like a real age.")
elif age >= 17:
    print("You can see G, PG, PG-13 and R.")
elif age >= 13:
    print("G, PG and PG-13. R only with a parent.")
else:
    print("G, and PG if a parent says okay.")

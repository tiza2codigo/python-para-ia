hour = int(input("What time is it? (0-23): "))

if hour < 0 or hour > 23:
    print("That hour doesn't exist")
elif hour >= 6 and hour <= 11:
    print("Good morning!")
elif hour >= 12 and hour <= 17:
    print("Good afternoon!")
else:
    print("Good evening!")

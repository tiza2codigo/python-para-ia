movies = []
while True:
    option = input("1) Add 2) List 3) Watched 4) Quit: ")
    if option == "1":
        movies.append(input("Title: "))
    elif option == "2":
        for movie in movies:
            print("-", movie)
    elif option == "3":
        title = input("Which one did you watch? ")
        if title in movies:
            movies.remove(title)
        else:
            print("That's not on the list")
    elif option == "4":
        break

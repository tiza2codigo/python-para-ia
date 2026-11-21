movies = []
while True:
    option = input("1) Añadir 2) Ver 3) Vista 4) Salir: ")
    if option == "1":
        movies.append(input("Título: "))
    elif option == "2":
        for movie in movies:
            print("-", movie)
    elif option == "3":
        title = input("¿Cuál has visto? ")
        if title in movies:
            movies.remove(title)
        else:
            print("No está en la lista")
    elif option == "4":
        break

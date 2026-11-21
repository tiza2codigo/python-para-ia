# Mis películas pendientes
movies = ["Matrix", "Coco", "Titanic"]
movies.append("Regreso al futuro")
movies.append("Alien")
movies.remove("Coco")  # ya la he visto
movies.sort()
print("Pendientes:", len(movies))
for number, title in enumerate(movies, start=1):
    print(f"{number}. {title}")

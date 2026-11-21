def two_movies():
    print("  empiezo")
    yield "Matrix"
    print("  sigo por donde iba")
    yield "Coco"
    print("  ya no me quedan")


gen = two_movies()
print(gen)
print(next(gen))
print(next(gen))
print(next(gen))

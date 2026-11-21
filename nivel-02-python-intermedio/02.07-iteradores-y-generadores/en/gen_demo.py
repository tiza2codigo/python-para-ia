def two_movies():
    print("  starting")
    yield "The Matrix"
    print("  picking up where I left off")
    yield "Coco"
    print("  all out")


gen = two_movies()
print(gen)
print(next(gen))
print(next(gen))
print(next(gen))

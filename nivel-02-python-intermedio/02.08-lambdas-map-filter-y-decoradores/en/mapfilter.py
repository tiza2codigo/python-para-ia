titles = ["The Matrix", "Titanic", "Coco", "Up"]

upper = map(lambda t: t.upper(), titles)
print(upper)
print(list(upper))

short = filter(lambda t: len(t) <= 4, titles)
print(list(short))

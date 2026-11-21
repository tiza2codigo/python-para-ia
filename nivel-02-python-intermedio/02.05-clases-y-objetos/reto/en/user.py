class User:
    def __init__(self, name):
        self.name = name
        self.watched = []

    def watch(self, movie):
        self.watched.append(movie)

    def count(self):
        return len(self.watched)


ana = User("Ana")
leo = User("Leo")
ana.watch("Coco")
ana.watch("Titanic")
leo.watch("Alien")
print(ana.name, ana.count())
print(leo.name, leo.count())

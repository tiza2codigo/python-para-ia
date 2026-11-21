class Movie:
    def __init__(self, title, year, rating):
        self.title = title
        self.year = year
        self.rating = rating

    def describe(self):
        return f"{self.title} ({self.year}) · {self.rating}"

    def is_classic(self, cutoff=1990):
        return self.year < cutoff

    def is_good():
        return self.rating >= 8
print(coco.is_good())
coco = Movie("Coco", 2017, 8.4)

print(alien.describe())
print(coco.title, coco.year)
print(alien.is_classic())
print(matrix.is_classic())
print(matrix.is_classic(cutoff=2000))
print(coco)

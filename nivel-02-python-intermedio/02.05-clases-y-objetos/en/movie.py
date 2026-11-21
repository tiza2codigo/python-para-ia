class Movie:
    def __init__(self, title, year, rating):
        self.title = title
        self.year = year
        self.rating = rating

    def describe(self):
        return f"{self.title} ({self.year}) · {self.rating}"

    def is_classic(self, cutoff=1990):
        return self.year < cutoff

    def rate(self, new_rating):
        if new_rating < 0 or new_rating > 10:
            raise ValueError("Rating must be between 0 and 10")
        self.rating = new_rating
coco = Movie("Coco", 2017, 8.4)
coco.rate(9.1)
print(coco.describe())
coco.rate(11)
print(coco.describe())
print(matrix.is_classic(cutoff=2000))
print(coco)

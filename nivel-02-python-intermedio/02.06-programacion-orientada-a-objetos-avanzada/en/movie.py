class Movie:
    def __init__(self, title, year, rating):
        self.title = title
        self.year = year
        self.rating = rating

    def __repr__(self): ...
    def __eq__(self, other): ...

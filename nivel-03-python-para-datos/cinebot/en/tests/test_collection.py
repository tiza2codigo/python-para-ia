from cinebot.models import Collection, Movie


def sample() -> Collection:
    mine = Collection("Test")
    mine.add(Movie("The Matrix", 1999, 8.7))
    mine.add(Movie("Coco", 2017, 8.4))
    mine.add(Movie("Back to the Future", 1985, 9.1))
    return mine


def test_best_empty():
    assert Collection("Test").best(3) == []


def test_best_more_than_available():
    assert len(sample().best(10)) == 3


def test_best_normal():
    titles = [movie.title for movie in sample().best(2)]
    assert titles == ["Back to the Future", "The Matrix"]

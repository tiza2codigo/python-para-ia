from time import perf_counter

from cinebot.data import DATA
from cinebot.nlp import review_sentiment
from cinebot.vision import predict_poster

POSTER = DATA / "posters" / "movies" / "1867.png"
for attempt in [1, 2, 3]:
    start = perf_counter()
    predict_poster(POSTER)
    review_sentiment("I loved it.")
    print(f"{attempt}: {perf_counter() - start:.2f} s")

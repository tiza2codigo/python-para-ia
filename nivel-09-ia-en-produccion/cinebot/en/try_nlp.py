import time

from cinebot.nlp import review_sentiment

for text in ["I loved the script. A perfect ten.",
             "Very disappointing. Not recommended."]:
    start = time.perf_counter()
    label = review_sentiment(text)
    print(f"{label} in {time.perf_counter() - start:.2f} s")

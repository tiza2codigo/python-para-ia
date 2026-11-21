titles = ["The Matrix", "Back to the Future",
          "Coco", "Spirited Away"]
letters = {t: len(t.replace(" ", ""))
           for t in titles if len(t.split()) > 1}
print(letters)

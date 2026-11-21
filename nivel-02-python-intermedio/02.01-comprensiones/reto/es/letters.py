titles = ["Matrix", "Regreso al futuro",
          "Coco", "El viaje de Chihiro"]
letters = {t: len(t.replace(" ", ""))
           for t in titles if len(t.split()) > 1}
print(letters)

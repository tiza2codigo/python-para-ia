from search import search

query = "una nave perdida en el espacio"
search(query, k=3, where={"year": {"$gt": 2015}})
print("---")
search(query, k=3, where={"genre": "Animación"})

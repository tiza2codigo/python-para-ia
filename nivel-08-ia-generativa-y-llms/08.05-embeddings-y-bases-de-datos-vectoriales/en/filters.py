from search import search

query = "a ship lost in space"
search(query, k=3, where={"year": {"$gt": 2015}})
print("---")
search(query, k=3, where={"genre": "Animation"})

from cinebot.data import load_catalog

df = load_catalog()
docs = df[df["genre"] == "Documentary"]

print(len(docs), "documentaries out of", len(df))
print("P(rating > 7 | documentary):", round((docs["rating"] > 7).mean(), 3))
print("P(rating > 7):", round((df["rating"] > 7).mean(), 3))

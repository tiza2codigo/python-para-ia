from cinebot.data import load_catalog

df = load_catalog()
docs = df[df["genre"] == "Documental"]

print(len(docs), "documentales de", len(df))
print("P(nota > 7 | documental):", round((docs["rating"] > 7).mean(), 3))
print("P(nota > 7):", round((df["rating"] > 7).mean(), 3))

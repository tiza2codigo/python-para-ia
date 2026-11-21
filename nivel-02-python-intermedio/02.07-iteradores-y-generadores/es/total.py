from reader import read_rows

total = 0
count = 0
for row in read_rows("big_movies.csv"):
    total += float(row["rating"])
    count += 1
print(f"Filas: {count}")
print(f"Suma de notas: {total:.1f}")
print(f"Nota media: {total / count:.2f}")

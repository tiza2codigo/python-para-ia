from reader import read_rows

total = 0
count = 0
for row in read_rows("big_movies.csv"):
    total += float(row["rating"])
    count += 1
print(f"Rows: {count}")
print(f"Sum of ratings: {total:.1f}")
print(f"Average rating: {total / count:.2f}")

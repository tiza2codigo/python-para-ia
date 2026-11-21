import sys

from reader import read_rows

as_list = [float(row["rating"]) for row in read_rows("big_movies.csv")]
as_gen = (float(row["rating"]) for row in read_rows("big_movies.csv"))
print("List:", sys.getsizeof(as_list), "bytes")
print("Generator:", sys.getsizeof(as_gen), "bytes")
print(sum(as_list) == sum(as_gen))

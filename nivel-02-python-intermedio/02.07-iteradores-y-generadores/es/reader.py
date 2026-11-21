import csv


def read_rows(path):
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            yield row

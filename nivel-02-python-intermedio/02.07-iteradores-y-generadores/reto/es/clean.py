def clean_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                yield line


print(list(clean_lines("watchlist.txt")))

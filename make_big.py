text = open("book.txt", encoding="utf-8").read()

with open("big.txt", "w", encoding="utf-8") as f:
    for i in range(200):
        f.write(text + "\n")
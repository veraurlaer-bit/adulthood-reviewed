# Entry program for a make.fun one-line contest.
LINE = "One star: no manual, sleep never holds a charge, bills never stop, and the warranty expired at eighteen, so do not buy."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

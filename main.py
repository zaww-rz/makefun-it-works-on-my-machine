"""One-line excuse for the make.fun bounty
"It Works on My Machine: One Line Excuse".

The line is 119 characters, within the bounty's 200-character limit.
Character count verified with Python len(); the em dash counts as 1 character.
"""

LINE = "It works on my machine — the one running Python 3.7, Node 10, and a config file I edited at 2 a.m. and never committed."


def main():
    print(LINE)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

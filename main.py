# last-100: writes the entry line to /output/entry.txt.
# The line: a steak dinner for Dad, repaying a month of beans.
# Every word earns its place: the buy (steak dinner), the amount ($100),
# the moment (this time, watching him order), and the why (beans for steak).
"""One-line entry: what I would spend my last $100 on, and why."""

LINE = "I'd spend my last $100 on a steak dinner for my dad, the man who ate beans for a month so I could eat steak — and this time I'd finally watch him order without checking the prices."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

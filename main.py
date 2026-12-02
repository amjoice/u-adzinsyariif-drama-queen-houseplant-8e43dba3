import os

LINE = "You watered the fake plant twice this week. I have been dying politely for 47 days. We are not the same."


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


def main():
    write_entry()


if __name__ == "__main__":
    main()

import os

LINE = "You watered the fake plant twice this week. I have been dying politely for 47 days. We are not the same."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

import os

ENTRY = (
    "★★★★☆ Would return: service ignores my bowl, reheats chicken at "
    "midnight, shares none, apologizes to the smoke alarm; but his left "
    "sock smells like home, so I stay."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

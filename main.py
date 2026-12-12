import os

TEXT = (
    "I didn't drop you — I eloped with the microwave for 40 seconds. "
    "It screams on my frequency every time you reheat soup, and my "
    "little light is still blushing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

import os

ENTRY = "Don't tell your sister her casserole tasted like a Yankee Candle. Why is she typing?? Love Mom"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

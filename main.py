import os

LINE = (
    "BTC closes tomorrow at $48,240: thin weekend books "
    "let crowded shorts under $47,000 squeeze through Friday's $47,858 high, "
    "and Monday's ETF bid chases it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

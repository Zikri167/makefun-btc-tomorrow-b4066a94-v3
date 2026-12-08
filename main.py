import os

ENTRY = (
    "Wednesday BTC breaks $46,191 after the 19:00Z FOMC print, through $45,868, "
    "and closes at $44,455, because a hawkish dot plot forces leveraged longs "
    "under the $48,254 lower high to sell, and stops beneath it fire into a bid "
    "thinned by last week's washout. Any hourly close above $48,254 at any "
    "point on Wednesday before the close voids this call."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

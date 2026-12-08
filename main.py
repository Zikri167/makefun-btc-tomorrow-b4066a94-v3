import os

ENTRY = (
    "Wednesday BTC squeezes through $48,767 after the 19:00Z FOMC print and reaches "
    "$50,254 by the close, because the 25bp hike is 82.6% priced and crowded shorts "
    "cover once the dot plot lands softer than positioning fears. A 4-hour close "
    "below $46,191 invalidates the call."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

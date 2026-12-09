"""ETH tomorrow price-call entry."""

import os

ENTRY = (
    "ETH slides lower tomorrow toward $1,380 as soft BTC drags failed $1,450 "
    "reclaims into liquidation; a reclaim and hold above $1,475 invalidates "
    "the call."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as stream:
            stream.write(f"{ENTRY}\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as stream:
            stream.write(f"{ENTRY}\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

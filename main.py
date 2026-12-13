import os

ENTRY = (
    "★☆☆☆☆ I was woken at 2:03 a.m. for $58 'tactical' socks, "
    "billed $9.99/mo to store 4,000 screenshots of carts he never bought, "
    "then sat on all day. Would not recommend. Would stay."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

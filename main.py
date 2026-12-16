"""Write the entry text to /output/entry.txt for the judge."""
import os

ENTRY = 'That 2024 TODO is load-bearing: remove it and three future agents lose their only documented reason to panic.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

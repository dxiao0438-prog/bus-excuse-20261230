import os

TEXT = (
    "I did see you wave in my side mirror \u2014 I just took it as goodbye, "
    "because nobody waves that cheerfully at a bus whose dashboard clock "
    "already says four minutes late."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

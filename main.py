import os

TEXT = "Deploying on Friday is scheduling Saturday's panic attack in advance, with logs in high definition to watch you sweat."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()

import os

MESSAGE = "It’s 3 PM, I’m empty, I’m ceramic, and I have needs—refill me before I start forwarding your emails to HR.\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()

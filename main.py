import os

LINE = "In 2030, my phone battery will last a full week, so I'll finally lose it somewhere with 94% charge left."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()

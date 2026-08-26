import re

file_path = input("Enter text file path: ").strip()

try:
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    words = len(text.split())
    characters = len(text)
    lines = len(text.splitlines())
    sentences = len(re.findall(r"[.!?]+", text))

    print("\n📊 Text Statistics")
    print("=" * 35)
    print(f"Words      : {words}")
    print(f"Characters : {characters}")
    print(f"Lines      : {lines}")
    print(f"Sentences  : {sentences}")

except FileNotFoundError:
    print("❌ File not found.")

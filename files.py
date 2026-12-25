from pathlib import Path

path = Path(__file__).parent / "diary.txt"

with open(path, "w", encoding="utf-8") as file:
    file.write("Day 3 started\n")
    file.write("Namaskar, OJT!\n")

with open(path, "a", encoding="utf-8") as file:
    file.write("I can write files now\n")

with open(path, encoding="utf-8") as file:
    text = file.read()

print(text)
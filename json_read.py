import json
from pathlib import Path

path = Path(__file__).parent / "student.json"

with open(path, encoding="utf-8") as file:
    student = json.load(file)

print(type(student))
print(student["name"], "scored", student["marks"])
print("First skill:", student["skills"][0])

student["marks"] = 80
student["skills"].append("JSON")

with open(path, "w", encoding="utf-8") as file:
    json.dump(student, file, indent=2, ensure_ascii=False)

print("Skills now:", len(student["skills"]))
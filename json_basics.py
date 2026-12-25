import json
from pathlib import Path

path = Path(__file__).parent / "student.json"

student = {
    "name": "Asha",
    "city": "अहिल्यानगर",
    "marks": 72,
    "is_student": True,
    "phone": None,
    "skills": ["Python", "GitHub"],
}

with open(path, "w", encoding="utf-8") as file:
    json.dump(student, file, indent=2, ensure_ascii=False)

print("Saved", path.name)
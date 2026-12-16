
import json
from models import Student, Course

FILE_NAME = "data.json"


def save_data(students, courses):
    data = {
        "students": [],
        "courses": []
    }

    for s in students:
        data["students"].append(s.to_dict())

    for c in courses:
        data["courses"].append(c.to_dict())

    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)


def load_data():
    try:
        with open(FILE_NAME, "r") as f:
            data = json.load(f)

    except FileNotFoundError:
        return [], []

    students = []
    courses = []

    for s in data.get("students", []):
        student = Student(
            s["id"],
            s["name"],
            s["age"],
            s.get("courses", [])
        )
        students.append(student)

    for c in data.get("courses", []):
        course = Course(
            c["id"],
            c["name"],
            c.get("students", [])
        )
        courses.append(course)

    return students, courses

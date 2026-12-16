
from models import Student, Course
from storage import save_data, load_data


def get_number(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Numbers only, try again")


def next_id(items):
    biggest = 0
    for item in items:
        if item.record_id > biggest:
            biggest = item.record_id
    return biggest + 1


def find_by_id(items, record_id):
    for item in items:
        if item.record_id == record_id:
            return item
    return None


def add_student(students):
    name = input("Name: ").strip()

    if name == "":
        print("Name cannot be empty")
        return

    age = get_number("Age: ")

    students.append(
        Student(next_id(students), name, age)
    )

    print("Student added")


def list_students(students):
    if len(students) == 0:
        print("No students yet")
        return

    for s in students:
        print(
            f"{s.record_id}. {s.name}, "
            f"age {s.age}, courses: {s.courses}"
        )


def search_students(students):
    text = input("Search name: ").strip().lower()
    found = False

    for s in students:
        if text in s.name.lower():
            print(f"{s.record_id}. {s.name}")
            found = True

    if not found:
        print("No match")


def update_student(students):
    student = find_by_id(
        students, get_number("Student id: ")
    )

    if student is None:
        print("No such student")
        return

    new_name = input("New name: ").strip()

    if new_name:
        student.name = new_name

    student.age = get_number("New age: ")

    print("Student updated")


def delete_student(students, courses):
    student = find_by_id(
        students, get_number("Student id: ")
    )

    if student is None:
        print("No such student")
        return

    students.remove(student)

    for c in courses:
        if student.record_id in c.students:
            c.students.remove(student.record_id)

    print("Student deleted")


def add_course(courses):
    name = input("Course name: ").strip()

    if name == "":
        print("Name cannot be empty")
        return

    courses.append(
        Course(next_id(courses), name)
    )

    print("Course added")


def enroll_student(students, courses):
    student = find_by_id(
        students, get_number("Student id: ")
    )

    course = find_by_id(
        courses, get_number("Course id: ")
    )

    if student is None or course is None:
        print("Student or course not found")
        return

    student.enroll(course.name)
    course.add_student(student.record_id)

    print("Student enrolled successfully")


def list_courses(courses):
    if len(courses) == 0:
        print("No courses yet")
        return

    for c in courses:
        print(
            f"{c.record_id}. {c.name}, "
            f"students: {c.students}"
        )


def main():
    students, courses = load_data()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. List Students")
        print("3. Search Students")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Add Course")
        print("7. List Courses")
        print("8. Enroll Student")
        print("9. Save Data")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            list_students(students)

        elif choice == "3":
            search_students(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students, courses)

        elif choice == "6":
            add_course(courses)

        elif choice == "7":
            list_courses(courses)

        elif choice == "8":
            enroll_student(students, courses)

        elif choice == "9":
            save_data(students, courses)
            print("Data saved successfully")

        elif choice == "0":
            save_data(students, courses)
            print("Data saved. Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()

def main():
    students, courses = load_data()

    while True:
        print("\nSTUDENT RECORDS MANAGER")
        print("1. Add Student")
        print("2. List Students")
        print("3. Search Students")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Add Course")
        print("7. Enroll Student")
        print("8. List Courses")
        print("0. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            list_students(students)

        elif choice == "3":
            search_students(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students, courses)

        elif choice == "6":
            add_course(courses)

        elif choice == "7":
            enroll_student(students, courses)

        elif choice == "8":
            list_courses(courses)

        elif choice == "0":
            save_data(students, courses)
            print("Thank you!")
            break

        else:
            print("Choose a number from the menu")
            continue

        save_data(students, courses)


if __name__ == "__main__":
    main()

def main():
    students, courses = load_data()

    while True:
        print("\nSTUDENT RECORDS MANAGER")
        print("1. Add Student")
        print("2. List Students")
        print("3. Search Students")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Add Course")
        print("7. Enroll Student")
        print("8. List Courses")
        print("0. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            list_students(students)

        elif choice == "3":
            search_students(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students, courses)

        elif choice == "6":
            add_course(courses)

        elif choice == "7":
            enroll_student(students, courses)

        elif choice == "8":
            list_courses(courses)

        elif choice == "0":
            save_data(students, courses)
            print("Thank you!")
            break

        else:
            print("Choose a number from the menu")
            continue

        save_data(students, courses)


if __name__ == "__main__":
    main()

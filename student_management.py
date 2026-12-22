import json
from pathlib import Path

DATA_FILE = Path("students.json")


def load_students():
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print("Data file theek se read nahi hui; naya record shuru kar rahe hain.")
    return {}


def save_students(students):
    DATA_FILE.write_text(
        json.dumps(students, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )


def add_student(students):
    roll = input("Roll number: ").strip()

    if not roll:
        print("Roll number khaali nahi ho sakta.")
        return
    if roll in students:
        print("Yeh roll number pehle se maujood hai.")
        return

    name = input("Student ka naam: ").strip()
    student_class = input("Class: ").strip()

    try:
        marks = float(input("Marks (0–100): "))
        if not 0 <= marks <= 100:
            raise ValueError
    except ValueError:
        print("Marks 0 se 100 ke beech number hone chahiye.")
        return

    students[roll] = {
        "name": name,
        "class": student_class,
        "marks": marks
    }
    save_students(students)
    print("Student add ho gaya!")


def show_students(students):
    if not students:
        print("Abhi koi student record nahi hai.")
        return

    print("\nRoll No. | Naam                 | Class      | Marks")
    print("-" * 58)
    for roll, student in students.items():
        print(
            f"{roll:<8} | {student['name']:<20} | "
            f"{student['class']:<10} | {student['marks']}"
        )


def search_student(students):
    roll = input("Jis roll number ko dhoondhna hai: ").strip()
    student = students.get(roll)

    if student:
        print(f"Naam: {student['name']}")
        print(f"Class: {student['class']}")
        print(f"Marks: {student['marks']}")
    else:
        print("Student nahi mila.")


def update_marks(students):
    roll = input("Student ka roll number: ").strip()

    if roll not in students:
        print("Student nahi mila.")
        return

    try:
        marks = float(input("Naye marks (0–100): "))
        if not 0 <= marks <= 100:
            raise ValueError
    except ValueError:
        print("Marks 0 se 100 ke beech number hone chahiye.")
        return

    students[roll]["marks"] = marks
    save_students(students)
    print("Marks update ho gaye!")


def delete_student(students):
    roll = input("Delete karne ke liye roll number: ").strip()

    if roll in students:
        del students[roll]
        save_students(students)
        print("Student record delete ho gaya.")
    else:
        print("Student nahi mila.")


def main():
    students = load_students()

    while True:
        print("\n===== Student Management System =====")
        print("1. Student add karo")
        print("2. Saare students dekho")
        print("3. Student search karo")
        print("4. Marks update karo")
        print("5. Student delete karo")
        print("6. Exit")

        choice = input("Apna option chuno (1–6): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_marks(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            print("Program band ho gaya. Bye!")
            break
        else:
            print("Kripya 1 se 6 tak ka option chuno.")


if __name__ == "__main__":
    main()
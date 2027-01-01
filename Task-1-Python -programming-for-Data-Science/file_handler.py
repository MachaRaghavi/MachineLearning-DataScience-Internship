import csv

from student import Student, SUBJECTS


FILE_NAME = "students.csv"


def save_students(students):

    fieldnames = [
        "student_id",
        "name",
        "python",
        "java",
        "maths"
    ]

    with open(
        FILE_NAME,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for student in students.values():

            writer.writerow(student.to_dict())


def load_students():

    students = {}

    try:

        with open(
            FILE_NAME,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                try:

                    marks = {
                        subject: float(row[subject.lower()])
                        for subject in SUBJECTS
                    }

                    student = Student(
                        row["student_id"],
                        row["name"],
                        marks
                    )

                    if student.student_id in students:
                        print("Duplicate record skipped")

                        continue

                    students[student.student_id] = student

                except (ValueError, KeyError, TypeError):
                    print("Invalid record skipped")

    except FileNotFoundError:

        print("No previous student file found.")

    return students

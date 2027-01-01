from student import Student


def add_student(students, student):

    existing_ids = set(students.keys())

    if student.student_id in existing_ids:
        raise ValueError("Student ID already exists")

    students[student.student_id] = student


def view_students(students):

    return list(students.values())


def search_student(students, student_id):

    return students.get(student_id)


def update_student(students, student_id, marks):

    if student_id not in students:
        raise ValueError("Student not found")

    old_student = students[student_id]

    updated_student = Student(
        student_id,
        old_student.name,
        marks
    )

    students[student_id] = updated_student


def delete_student(students, student_id):

    if student_id not in students:
        raise ValueError("Student not found")

    del students[student_id]

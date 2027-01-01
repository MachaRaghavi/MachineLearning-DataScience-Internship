from student import Student, SUBJECTS

from operations import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)

from file_handler import save_students, load_students

from analysis import analyze_students


def get_marks():

    marks = {}

    for subject in SUBJECTS:

        while True:

            try:

                value = float(
                    input(f"Enter {subject} marks: ")
                )

                if 0 <= value <= 100:

                    marks[subject] = value
                    break

                else:

                    print("Marks must be between 0 and 100.")

            except ValueError:

                print("Please enter numbers only.")

    return marks


def display_student(student):

    print("\nStudent ID:", student.student_id)

    print("Student Name:", student.name)

    for subject, mark in student.marks.items():

        print(f"{subject} Marks: {mark:g}")

    print("Average:", round(student.calculate_average(), 2))

    print("Result:", student.get_result())


def main():

    students = load_students()

    print("\nWelcome to Student Performance Management System")

    print("Previously saved records:", len(students))

    while True:

        print("\n========== MAIN MENU ==========")

        print("1. Add Student")

        print("2. View All Students")

        print("3. Search Student")

        print("4. Update Student Marks")

        print("5. Delete Student")

        print("6. Calculate Student Result")

        print("7. Performance Analysis")

        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":

                student_id = input("Enter Student ID: ")

                name = input("Enter Student Name: ")

                marks = get_marks()

                student = Student(student_id, name, marks)

                add_student(students, student)

                save_students(students)

                print("Student added successfully!")

            elif choice == "2":

                records = view_students(students)

                if not records:

                    print("No student records found.")

                else:

                    for student in records:

                        display_student(student)

            elif choice == "3":

                student_id = input("Enter Student ID: ").strip()

                student = search_student(students, student_id)

                if student:

                    display_student(student)

                else:

                    print("Student not found.")

            elif choice == "4":

                student_id = input("Enter Student ID: ").strip()

                if student_id not in students:

                    print("Student not found.")

                else:

                    print("Enter updated marks:")

                    marks = get_marks()

                    update_student(students, student_id, marks)

                    save_students(students)

                    print("Student marks updated successfully!")

            elif choice == "5":

                student_id = input("Enter Student ID: ").strip()

                delete_student(students, student_id)

                save_students(students)

                print("Student deleted successfully!")

            elif choice == "6":

                student_id = input("Enter Student ID: ").strip()

                student = search_student(students, student_id)

                if student:

                    display_student(student)

                else:

                    print("Student not found.")

            elif choice == "7":

                analyze_students(students)

            elif choice == "8":

                save_students(students)

                print("Student records saved.")

                print("Thank you for using the application!")

                break

            else:

                print("Invalid choice. Please select 1 to 8.")

        except ValueError as error:

            print("Error:", error)

        except OSError as error:

            print("File operation error:", error)


if __name__ == "__main__":

    main()

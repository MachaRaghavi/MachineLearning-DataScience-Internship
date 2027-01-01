SUBJECTS = ("Python", "Java", "Maths")

class Student:

    def __init__(self, student_id, name, marks):

        student_id = str(student_id).strip()
        name = name.strip()

        if not student_id:
            raise ValueError("Student ID cannot be empty")

        if not name:
            raise ValueError("Student name cannot be empty")

        if not isinstance(marks, dict):
            raise ValueError("Marks must be a dictionary")

        self.student_id = student_id
        self.name = name
        self.marks = {}

        for subject in SUBJECTS:

            if subject not in marks:
                raise ValueError("Missing subject marks")

            try:
                value = float(marks[subject])

            except (ValueError, TypeError):
                raise ValueError("Marks must be numeric")

            if not 0 <= value <= 100:
                raise ValueError("Marks must be between 0 and 100")

            self.marks[subject] = value

    def calculate_average(self):

        return sum(self.marks.values()) / len(SUBJECTS)

    def get_result(self):

        if all(mark >= 40 for mark in self.marks.values()):
            return "Pass"

        return "Fail"

    def to_dict(self):

        return {
            "student_id": self.student_id,
            "name": self.name,
            "python": self.marks["Python"],
            "java": self.marks["Java"],
            "maths": self.marks["Maths"]
        }

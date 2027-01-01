import numpy as np
import pandas as pd

from student import SUBJECTS


def analyze_students(students):

    if not students:

        print("No student records available.")
        return

    records = [
        student.to_dict()
        for student in students.values()
    ]

    df = pd.DataFrame(records)

    subject_columns = [
        subject.lower()
        for subject in SUBJECTS
    ]

    df["average"] = df[subject_columns].mean(axis=1)

    print("\n========== STUDENT DATA ==========")

    print(df.to_string(index=False))

    print("\n========== SUBJECT ANALYSIS ==========")

    for subject in subject_columns:

        average = np.mean(df[subject].to_numpy())

        print(
            f"Average {subject.title()} Marks: "
            f"{average:.2f}"
        )

    overall_average = np.mean(
        df[subject_columns].to_numpy()
    )

    print(
        "\nOverall Average Marks:",
        round(float(overall_average), 2)
    )

    highest = df.loc[df["average"].idxmax()]

    lowest = df.loc[df["average"].idxmin()]

    print(
        "\nHighest Average:",
        highest["name"],
        round(float(highest["average"]), 2)
    )

    print(
        "Lowest Average:",
        lowest["name"],
        round(float(lowest["average"]), 2)
    )

    print("\n========== CORRELATION ==========")

    print(df[subject_columns].corr().round(2))

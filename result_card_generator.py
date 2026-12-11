"""Generate a formatted result card for one student."""


def format_name(name):
    # Remove extra spaces and capitalize each part of the student's name.
    return name.strip().title()


def get_valid_marks(subject):
    # Keep asking until the user enters a whole-number mark from 0 to 100.
    while True:
        raw_marks = input(f"Enter marks for {subject} (0-100): ").strip()
        try:
            marks = int(raw_marks)
            if 0 <= marks <= 100:
                return marks
            print("Invalid marks. Enter a value from 0 to 100.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def calculate_percentage(total, max_total):
    # Calculate the percentage safely using the maximum possible marks.
    if max_total <= 0:
        return 0.0
    return (total / max_total) * 100


def get_grade(percentage):
    # Return the grade that matches the supplied percentage.
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 50:
        return "D"
    return "Fail"


def get_valid_roll_number():
    # Accept only a non-empty roll number containing digits.
    while True:
        roll_number = input("Enter roll number (digits only): ").strip()
        if roll_number.isdigit():
            return roll_number
        print("Invalid roll number. Use digits only (for example, 1025).")


def main():
    # Collect student details, calculate the result, and print the result card.
    print("=" * 42)
    print("          STUDENT RESULT CARD")
    print("=" * 42)

    while True:
        raw_name = input("Enter student name: ")
        student_name = format_name(raw_name)
        if student_name:
            break
        print("Name cannot be empty.")

    roll_number = get_valid_roll_number()
    subjects = ["English", "Mathematics", "Science", "Computer", "Urdu"]
    subject_marks = {}

    for subject in subjects:
        subject_marks[subject] = get_valid_marks(subject)

    total = sum(subject_marks.values())
    max_total = len(subjects) * 100
    percentage = calculate_percentage(total, max_total)
    grade = get_grade(percentage)

    # A mark below 40 in any subject means the student fails overall.
    passed = all(mark >= 40 for mark in subject_marks.values())
    result = "Pass" if passed else "Fail"
    if not passed:
        grade = "Fail"

    print("\n" + "=" * 42)
    print("             STUDENT RESULT")
    print("=" * 42)
    print(f"Name       : {student_name}")
    print(f"Roll Number: {roll_number}")
    print("-" * 42)
    for subject, marks in subject_marks.items():
        print(f"{subject:<15}: {marks:>3}/100")
    print("-" * 42)
    print(f"Total      : {total}/{max_total}")
    print(f"Percentage : {percentage:.2f}%")
    print(f"Grade      : {grade}")
    print(f"Status     : {result}")
    print("=" * 42)


if __name__ == "__main__":
    main()

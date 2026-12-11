"""Analyze marks collected from all students in a class."""


def get_positive_integer(prompt):
    # Ask for a positive whole number and reject invalid values.
    while True:
        raw_value = input(prompt).strip()
        try:
            value = int(raw_value)
            if value > 0:
                return value
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_valid_mark(student_name):
    # Ask repeatedly until a student's mark is an integer from 0 to 100.
    while True:
        raw_mark = input(f"Enter marks for {student_name} (0-100): ").strip()
        try:
            mark = int(raw_mark)
            if 0 <= mark <= 100:
                return mark
            print("Invalid marks. Enter a value from 0 to 100.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def collect_student_data(student_count):
    # Collect student names and marks into two parallel lists using append().
    names = []
    marks = []

    for student_number in range(1, student_count + 1):
        while True:
            name = input(f"Enter name of student {student_number}: ").strip().title()
            if name:
                break
            print("Name cannot be empty.")

        names.append(name)
        marks.append(get_valid_mark(name))

    return names, marks


def display_analysis(names, marks):
    # Calculate and display class statistics, pass/fail counts, and rankings.
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    highest_scorers = [names[i] for i in range(len(marks)) if marks[i] == highest]
    lowest_scorers = [names[i] for i in range(len(marks)) if marks[i] == lowest]
    passed_count = sum(1 for mark in marks if mark >= 50)
    failed_count = len(marks) - passed_count
    above_average = [
        names[i] for i in range(len(marks)) if marks[i] > average
    ]

    print("\n" + "=" * 48)
    print("                 CLASS MARKS REPORT")
    print("=" * 48)
    print(f"Number of students : {len(names)}")
    print(f"Class average      : {average:.2f}")
    print(f"Highest mark       : {highest} ({', '.join(highest_scorers)})")
    print(f"Lowest mark        : {lowest} ({', '.join(lowest_scorers)})")
    print(f"Students passed    : {passed_count}")
    print(f"Students failed    : {failed_count}")

    print("\nStudents scoring above the class average:")
    if above_average:
        for name in above_average:
            print(f"- {name}")
    else:
        print("None")

    # Sort the marks from highest to lowest without changing the original list.
    print("\nMarks (highest to lowest):")
    print(", ".join(str(mark) for mark in sorted(marks, reverse=True)))
    print("=" * 48)


def main():
    # Run the class marks collection and analysis workflow.
    print("CLASS MARKS ANALYZER")
    student_count = get_positive_integer("How many students are in the class? ")
    names, marks = collect_student_data(student_count)
    display_analysis(names, marks)


if __name__ == "__main__":
    main()

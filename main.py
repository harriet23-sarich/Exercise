def calculate_average(marks):
    return sum(marks) / len(marks)


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "E"


if __name__ == "__main__":
    marks = [85, 90, 78, 92, 88]
    average = calculate_average(marks)
    grade = calculate_grade(average)

    print("student Grade Calculator - version 2")
    print("Average:", average)
    print("Grade:", grade)

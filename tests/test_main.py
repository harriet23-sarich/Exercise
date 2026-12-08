from main import calculate_average, calculate_grade


def test_calculate_average():
    marks = [85, 90, 78, 92, 88]
    assert calculate_average(marks) == 86.6


def test_calculate_grade():
    assert calculate_grade(95) == "A"
    assert calculate_grade(85) == "B"
    assert calculate_grade(75) == "C"
    assert calculate_grade(65) == "D"
    assert calculate_grade(55) == "E"

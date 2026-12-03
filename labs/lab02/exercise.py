def calculate_percentage(score, full_marks):
    return score / full_marks * 100


def get_grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 65:
        return "B"
    elif percentage >= 50:
        return "C"
    else:
        return "F"


def get_comment(grade):
    if grade == "A":
        return "Excellent"
    elif grade == "B":
        return "Good"
    elif grade == "C":
        return "Pass"
    else:
        return "Try again"

def make_report(score, full_marks):
    percentage = calculate_percentage(score, full_marks)
    grade = get_grade(percentage)
    return get_comment(grade)


print(make_report(42, 50))
print(make_report(30, 50))
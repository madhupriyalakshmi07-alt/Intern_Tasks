students = [
    {"name": "Alice", "Scores": [85, 92, 78, 90, 88]},
    {"name": "Bob", "Scores": [72, 65, 80, 68, 75]},
    {"name": "Charlie", "Scores": [95, 98, 92, 97, 94]},
    {"name": "Diana", "Scores": [55, 60, 58, 62, 50]},
    {"name": "Ethan", "Scores": [88, 84, 91, 79, 86]}
]

def calculate_average(scores):
    total = 0
    len_score = len(scores)

    for i in scores:
        total = total + i

    average = total / len_score
    return average


def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def get_top_scores(scores, n):
    scores.sort(reverse=True)
    return scores[:n]


def analyze_class(students):
    passed = 0
    failed = 0
    avgs = []

    print("===== Student Report =====")

    for student in students:
        name = student["name"]
        scores = student["Scores"]

        avg = calculate_average(scores)
        grade = get_grade(avg)
        avgs.append(avg)

        if avg >= 60:
            result = "PASS"
            passed += 1
        else:
            result = "FAIL"
            failed += 1

        print(f"Name: {name:7} | Average: {avg:.1f} | Grade: {grade} | {result}")

    class_average = sum(avgs) / len(avgs)
    high = max(avgs)
    low = min(avgs)

    print("\n===== Class Summary =====")
    print("Total Students:", len(students))
    print("Passed:", passed)
    print("Failed:", failed)
    print(f"Class Average: {class_average:.2f}")

    for i in range(len(students)):
        if avgs[i] == high:
            print("Highest Average:", students[i]["name"], high)

        if avgs[i] == low:
            print("Lowest Average:", students[i]["name"], low)

    print("\nFirst 3 students:")
    for s in students[:3]:
        print(s["name"])

    print("Last 2 students:")
    for s in students[-2:]:
        print(s["name"])


analyze_class(students)
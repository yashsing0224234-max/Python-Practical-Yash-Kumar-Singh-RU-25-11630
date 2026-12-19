# Name: Yash Kumar Singh
# Roll Number: RU-25-11630
# Unit: 1
# Question: 1.3

def grade(percent):
    for cutoff, letter in ((90, "A"), (75, "B"), (60, "C"), (40, "D")):
        if percent >= cutoff:
            return letter
    return "F"


def read_students():
    while True:
        try:
            n = int(input("Number of students: "))
            if n > 0:
                break
        except ValueError:
            pass
        print("Enter a positive whole number.")

    students = []
    for _ in range(n):
        roll = input("Roll no: ").strip()
        name = input("Name: ").strip()
        while True:
            try:
                marks = tuple(map(int, input("Four marks out of 100: ").split()))
                if len(marks) == 4 and all(0 <= m <= 100 for m in marks):
                    break
            except ValueError:
                pass
            print("Enter four whole numbers from 0 to 100.")
        students.append((roll, name, marks))
    return tuple(students)


def report(students):
    results = []
    sums = [0] * 4
    passing = 0
    print(f"{'Roll':<14} {'Name':<20} {'Total':>5} {'Percentage':>12} {'Grade':>6}")
    for roll, name, marks in students:
        m1, m2, m3, m4 = marks
        total = m1 + m2 + m3 + m4
        percent = total / 4
        results.append((name, percent))
        print(f"{roll:<14} {name:<20} {total:>5} {percent:>11.2f}% {grade(percent):>6}")
        for i, mark in enumerate(marks):
            sums[i] += mark
        if all(mark >= 40 for mark in marks):
            passing += 1
    ranked = sorted(results, key=lambda item: item[1], reverse=True)
    print("Topper:", ranked[0][0], f"({ranked[0][1]:.2f}%)")
    print("Lowest:", ranked[-1][0], f"({ranked[-1][1]:.2f}%)")
    print("Subject averages:", tuple(round(total / len(students), 2) for total in sums))
    print("Passed all subjects:", passing)
    print("Ranked names:", tuple(name for name, _ in ranked))


if __name__ == "__main__":
    report(read_students())

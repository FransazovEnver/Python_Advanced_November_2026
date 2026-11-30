numbers = int(input())

students = {}

for _ in range(numbers):
    name, grade = input().split()
    if name not in students:
        students[name] = []
    students[name].append(float(grade))

for name, grades in students.items():
    avg = sum(grades) / len(grades)
    print(f"{name} -> {' '.join([str(el) for el in grades])} (avg: {avg:.2f})")
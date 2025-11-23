def main():
    num_students = int(input("Введите количество студентов: "))

    students = []


    for i in range(num_students):
        name = input(f"Введите имя студента {i + 1}: ")
        grades_input = input("Введите оценки через пробел: ")
        grades = list(map(int, grades_input.split()))
        students.append([name, grades])


    averages = []

    for student in students:
        name = student[0]
        grades = student[1]


        total = 0
        count = 0
        for grade in grades:
            total += grade
            count += 1
        average = total / count

        averages.append(average)


    print("\nИмя        Средний балл")
    print("-" * 25)

    for i, student in enumerate(students):
        name = student[0]
        avg = averages[i]
        print(f"{name:<10} {avg:.1f}")


    max_avg = averages[0]
    min_avg = averages[0]
    best_student = students[0][0]
    worst_student = students[0][0]

    for i, avg in enumerate(averages):
        if avg > max_avg:
            max_avg = avg
            best_student = students[i][0]
        if avg < min_avg:
            min_avg = avg
            worst_student = students[i][0]

    print(f"\nЛучший студент: {best_student} ({max_avg:.1f})")
    print(f"Худший студент: {worst_student} ({min_avg:.1f})")


    group_total = 0
    group_count = 0
    for avg in averages:
        group_total += avg
        group_count += 1
    group_average = group_total / group_count

    print(f"Средний балл по группе: {group_average:.2f}")


    print("\n" + "=" * 30)
    print("Качественная оценка:")
    print("-" * 30)

    for i, student in enumerate(students):
        name = student[0]
        avg = averages[i]

        if avg >= 4.5:
            description = "Отлично"
        elif avg >= 3.5:
            description = "Хорошо"
        elif avg >= 2.5:
            description = "Удовлетворительно"
        else:
            description = "Плохо"

        print(f"{name}: {description}")


    print("\n" + "=" * 40)
    print("Студенты с высоким средним баллом (>= 4.5):")


    high_achievers = [students[i][0] for i in range(len(students)) if averages[i] >= 4.5]

    if high_achievers:
        for student in high_achievers:
            print(f"- {student}")
    else:
        print("Нет студентов с таким высоким средним баллом")


# Запуск программы
if __name__ == "__main__":
    main()
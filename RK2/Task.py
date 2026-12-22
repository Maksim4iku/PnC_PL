class Course:
    def __init__(self, course_id, title):
        self.course_id = course_id
        self.title = title

    def __repr__(self):
        return f"Course(id={self.course_id}, title='{self.title}')"


class StudentGroup:
    def __init__(self, group_id, name, course_id=None, avg_grade=0.0):
        self.group_id = group_id
        self.name = name
        self.course_id = course_id
        self.avg_grade = avg_grade

    def __repr__(self):
        return f"Group(id={self.group_id}, name='{self.name}', course_id={self.course_id}, avg_grade={self.avg_grade})"


class Enrollment:

    def __init__(self, group_id, course_id):
        self.group_id = group_id
        self.course_id = course_id

    def __repr__(self):
        return f"Enrollment(group_id={self.group_id}, course_id={self.course_id})"


def query_1(courses, groups):
    target_courses = [
        c for c in courses
        if "анализ" in c.title.lower() or "курс" in c.title.lower()
    ]
    return [
        (course.title, [g.name for g in groups if g.course_id == course.course_id])
        for course in target_courses
    ]


def query_2(courses, groups):
    course_avg_grades = []
    for course in courses:
        grades = [g.avg_grade for g in groups if g.course_id == course.course_id]
        if grades:
            avg = round(sum(grades) / len(grades), 2)
            course_avg_grades.append({"title": course.title, "avg": avg})

    return sorted(course_avg_grades, key=lambda x: x["avg"], reverse=True)


def query_3(courses, groups, enrollments):
    result = []
    seen_ids = set()
    for group in groups:
        if group.name.startswith("Группа И") and group.group_id not in seen_ids:
            seen_ids.add(group.group_id)
            course_ids = [
                e.course_id for e in enrollments if e.group_id == group.group_id
            ]
            course_titles = [c.title for c in courses if c.course_id in course_ids]
            result.append((group.name, course_titles))

    return result


def create_data():
    courses = [
        Course(1, "Математический анализ"),
        Course(2, "Программирование на Python"),
        Course(3, "Базы данных"),
        Course(4, "Физика")
    ]

    groups = [
        StudentGroup(101, "Группа ИТ-11", course_id=1, avg_grade=4.5),
        StudentGroup(102, "Группа ИТ-12", course_id=2, avg_grade=4.2),
        StudentGroup(103, "Группа ИБ-11", course_id=3, avg_grade=3.8),
        StudentGroup(104, "Группа ИТ-11", course_id=2, avg_grade=4.8)
    ]

    enrollments = [
        Enrollment(101, 1), Enrollment(101, 2),
        Enrollment(102, 2),
        Enrollment(103, 3),
        Enrollment(104, 2)
    ]
    return courses, groups, enrollments


def main():
    courses, groups, enrollments = create_data()

    print("--- Списки данных созданы ---\n")

    print(
        "ЗАПРОС 1: Список всех отделов (курсов), в названии которых есть слово 'отдел' "
        "(курс), и список работающих в них сотрудников (групп)."
    )
    for course_title, group_names in query_1(courses, groups):
        print(f"Курс: {course_title}")
        print(f"  Группы: {group_names}")
    print()

    print("ЗАПРОС 2: Список курсов со средней успеваемостью (зарплатой) групп, отсортированный по убыванию.")
    for item in query_2(courses, groups):
        print(f"Курс: {item['title']:<30} | Средняя успеваемость: {item['avg']}")
    print()

    print(
        "ЗАПРОС 3: Список всех групп, название которых начинается на 'Группа И', и названия их курсов (связь многие-ко-многим)."
    )
    for group_name, course_titles in query_3(courses, groups, enrollments):
        print(f"Группа: {group_name} | Курсы: {course_titles}")


if __name__ == "__main__":
    main()

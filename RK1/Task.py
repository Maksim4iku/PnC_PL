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
        self.course_id = course_id  # Для связи один-ко-многим
        self.avg_grade = avg_grade  # Дополнительный признак (по заданию 3)

    def __repr__(self):
        return f"Group(id={self.group_id}, name='{self.name}', course_id={self.course_id}, avg_grade={self.avg_grade})"


class Enrollment:

    def __init__(self, group_id, course_id):
        self.group_id = group_id
        self.course_id = course_id

    def __repr__(self):
        return f"Enrollment(group_id={self.group_id}, course_id={self.course_id})"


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

print("--- Списки данных созданы ---\n")

print(
    "ЗАПРОС 1: Список всех отделов (курсов), в названии которых есть слово 'отдел' (курс), и список работающих в них сотрудников (групп).")
target_courses = [c for c in courses if "анализ" in c.title.lower() or "курс" in c.title.lower()]
for course in target_courses:
    print(f"Курс: {course.title}")
    group_names = [g.name for g in groups if g.course_id == course.course_id]
    print(f"  Группы: {group_names}")
print()

print("ЗАПРОС 2: Список курсов со средней успеваемостью (зарплатой) групп, отсортированный по убыванию.")

course_avg_grades = []
for course in courses:
    grades = [g.avg_grade for g in groups if g.course_id == course.course_id]
    if grades:
        avg = round(sum(grades) / len(grades), 2)
        course_avg_grades.append({"title": course.title, "avg": avg})

course_avg_grades.sort(key=lambda x: x["avg"], reverse=True)

for item in course_avg_grades:
    print(f"Курс: {item['title']:<30} | Средняя успеваемость: {item['avg']}")
print()

print(
    "ЗАПРОС 3: Список всех групп, название которых начинается на 'Группа И', и названия их курсов (связь многие-ко-многим).")
target_groups = [g for g in groups if g.name.startswith("Группа И")]

seen_ids = set()
for group in target_groups:
    if group.group_id not in seen_ids:
        seen_ids.add(group.group_id)
        course_ids = [e.course_id for e in enrollments if e.group_id == group.group_id]
        course_titles = [c.title for c in courses if c.course_id in course_ids]

        print(f"Группа: {group.name} | Курсы: {course_titles}")

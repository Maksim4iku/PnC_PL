import unittest

from RK2 import Task


class TestQueries(unittest.TestCase):
    def test_query_1(self):
        """Отбор курсов по названию и связь один-ко-многим."""
        courses = [
            Task.Course(1, "Математический АНАЛИЗ"),
            Task.Course(2, "Курс Python"),
            Task.Course(3, "Базы данных"),
            Task.Course(4, "Курс физики"),
        ]
        groups = [
            Task.StudentGroup(101, "Группа 1", course_id=1),
            Task.StudentGroup(102, "Группа 2", course_id=1),
            Task.StudentGroup(103, "Группа 3", course_id=2),
            Task.StudentGroup(104, "Группа 4", course_id=3),
        ]
        expected = [
            ("Математический АНАЛИЗ", ["Группа 1", "Группа 2"]),
            ("Курс Python", ["Группа 3"]),
            ("Курс физики", []),
        ]

        self.assertEqual(Task.query_1(courses, groups), expected)

    def test_query_2(self):
        """Расчёт, округление и сортировка средней успеваемости."""
        courses = [
            Task.Course(1, "Математика"),
            Task.Course(2, "Python"),
            Task.Course(3, "Базы данных"),
            Task.Course(4, "Физика"),
        ]
        groups = [
            Task.StudentGroup(101, "Группа 1", course_id=1, avg_grade=4.12),
            Task.StudentGroup(102, "Группа 2", course_id=1, avg_grade=4.33),
            Task.StudentGroup(103, "Группа 3", course_id=1, avg_grade=4.56),
            Task.StudentGroup(104, "Группа 4", course_id=2, avg_grade=4.8),
            Task.StudentGroup(105, "Группа 5", course_id=3, avg_grade=3.7),
        ]
        expected = [
            {"title": "Python", "avg": 4.8},
            {"title": "Математика", "avg": 4.34},
            {"title": "Базы данных", "avg": 3.7},
        ]

        self.assertEqual(Task.query_2(courses, groups), expected)

    def test_query_3(self):
        """Фильтрация групп и связь многие-ко-многим без дублей."""
        courses = [
            Task.Course(1, "Математика"),
            Task.Course(2, "Python"),
            Task.Course(3, "Физика"),
        ]
        groups = [
            Task.StudentGroup(101, "Группа ИТ-11"),
            Task.StudentGroup(102, "Группа МТ-11"),
            Task.StudentGroup(103, "Группа ИТ-11"),
            Task.StudentGroup(104, "Группа ИБ-12"),
            Task.StudentGroup(101, "Группа ИТ-11"),
        ]
        enrollments = [
            Task.Enrollment(101, 2),
            Task.Enrollment(101, 1),
            Task.Enrollment(101, 1),
            Task.Enrollment(102, 3),
            Task.Enrollment(103, 3),
        ]
        expected = [
            ("Группа ИТ-11", ["Математика", "Python"]),
            ("Группа ИТ-11", ["Физика"]),
            ("Группа ИБ-12", []),
        ]

        self.assertEqual(Task.query_3(courses, groups, enrollments), expected)


if __name__ == "__main__":
    unittest.main()

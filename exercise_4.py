class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if (
            isinstance(lecturer, Lecturer)
            and course in self.courses_in_progress
            and course in lecturer.courses_attached
        ):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
            return None
        else:
            return "Ошибка"

    def average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for grades in self.grades.values():
            all_grades.extend(grades)
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        courses_in_progress_str = ", ".join(self.courses_in_progress)
        finished_courses_str = ", ".join(self.finished_courses)
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за домашние задания: {self.average_grade()}\n"
            f"Курсы в процессе изучения: {courses_in_progress_str}\n"
            f"Завершенные курсы: {finished_courses_str}"
        )

    def __gt__(self, other):
        if not isinstance(other, Student):
            return self.average_grade() > other.average_grade()

    def __lt__(self, other):
        if not isinstance(other, Student):
            return self.average_grade() < other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return self.average_grade() == other.average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for grades in self.grades.values():
            all_grades.extend(grades)
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за лекции: {self.average_grade()}"
        )

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return self.average_grade() > other.average_grade()

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return self.average_grade() < other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return self.average_grade() == other.average_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (
            isinstance(student, Student)
            and course in self.courses_attached
            and course in student.courses_in_progress
        ):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
            return None
        else:
            return "Ошибка"

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


def average_hw_grade(students_list, course_name):
    if not students_list:
        return 0

    total_grades = []
    for student in students_list:
        if isinstance(student, Student) and course_name in student.grades:
            total_grades.extend(student.grades[course_name])

    if not total_grades:
        return 0

    return sum(total_grades) / len(total_grades)


def average_lecture_grade(lecturers_list, course_name):
    if not lecturers_list:
        return 0

    total_grades = []
    for lecturer in lecturers_list:
        if isinstance(lecturer, Lecturer) and course_name in lecturer.grades:
            total_grades.extend(lecturer.grades[course_name])

    if not total_grades:
        return 0

    return sum(total_grades) / len(total_grades)


student1 = Student("Анна", "Смирнова", "Ж")
student1.courses_in_progress += ["Python", "Git"]
student1.finished_courses += ["Введение в программирование"]

student2 = Student("Петр", "Иванов", "М")
student2.courses_in_progress += ["Python", "Java"]
student2.finished_courses += ["Основы баз данных"]

lecturer1 = Lecturer("Алексей", "Соколов")
lecturer1.courses_attached += ["Python", "Java"]

lecturer2 = Lecturer("Елена", "Попова")
lecturer2.courses_attached += ["Python", "Git"]

reviewer1 = Reviewer("Дмитрий", "Козлов")
reviewer1.courses_attached += ["Python", "Git"]

reviewer2 = Reviewer("Ольга", "Морозова")
reviewer2.courses_attached += ["Python", "Java"]

reviewer1.rate_hw(student1, "Python", 9)
reviewer1.rate_hw(student1, "Python", 8)
reviewer1.rate_hw(student1, "Git", 7)

reviewer2.rate_hw(student2, "Python", 6)
reviewer2.rate_hw(student2, "Python", 8)
reviewer2.rate_hw(student2, "Java", 9)

student1.rate_lecture(lecturer1, "Python", 10)
student1.rate_lecture(lecturer1, "Python", 9)
student1.rate_lecture(lecturer2, "Python", 8)

student2.rate_lecture(lecturer1, "Python", 7)
student2.rate_lecture(lecturer1, "Java", 9)
student2.rate_lecture(lecturer2, "Python", 6)

print("=== Оценки студентов ===")
print(f"student1.grades: {student1.grades}")
print(f"student2.grades: {student2.grades}")

print("\n=== Оценки лекторов ===")
print(f"lecturer1.grades: {lecturer1.grades}")
print(f"lecturer2.grades: {lecturer2.grades}")

print("\n=== Информация о студентах ===")
print(student1)
print()
print(student2)

print("\n=== Информация о лекторах ===")
print(lecturer1)
print()
print(lecturer2)

print("\n=== Информация о ревьюверах ===")
print(reviewer1)
print()
print(reviewer2)

print("\n=== Сравнение студентов ===")
print(f"student1 > student2: {student1 > student2}")
print(f"student1 < student2: {student1 < student2}")
print(f"student1 == student2: {student1 == student2}")

print("\n=== Сравнение лекторов ===")
print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")
print(f"lecturer1 < lecturer2: {lecturer1 < lecturer2}")
print(f"lecturer1 == lecturer2: {lecturer1 == lecturer2}")

print("\n=== Средние оценки по курсам ===")
students_list = [student1, student2]
lecturers_list = [lecturer1, lecturer2]

print(
    f"Средняя оценка за ДЗ по курсу Python: {average_hw_grade(students_list, 'Python')}"
)
print(f"Средняя оценка за ДЗ по курсу Java: {average_hw_grade(students_list, 'Java')}")
print(f"Средняя оценка за ДЗ по курсу Git: {average_hw_grade(students_list, 'Git')}")

print(
    f"\nСредняя оценка за лекции по курсу Python: {average_lecture_grade(lecturers_list, 'Python')}"
)
print(
    f"Средняя оценка за лекции по курсу Java: {average_lecture_grade(lecturers_list, 'Java')}"
)
print(
    f"Средняя оценка за лекции по курсу Git: {average_lecture_grade(lecturers_list, 'Git')}"
)

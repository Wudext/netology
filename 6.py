class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if (isinstance(lecturer, Lecturer)
                and course in self.courses_in_progress
                and course in lecturer.courses_attached
                and 0 <= grade <= 10):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def average(self):
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {self.average()}\n'
                f'Курсы в процессе изучения: {", ".join(self.courses_in_progress)}\n'
                f'Завершенные курсы: {", ".join(self.finished_courses)}')

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.average() < other.average()

    def __le__(self, other):
        if isinstance(other, Student):
            return self.average() <= other.average()

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.average() == other.average()

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.average() > other.average()

    def __ge__(self, other):
        if isinstance(other, Student):
            return self.average() >= other.average()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average(self):
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):
        return (f'{super().__str__()}\n'
                f'Средняя оценка за лекции: {self.average()}')

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.average() < other.average()

    def __le__(self, other):
        if isinstance(other, Lecturer):
            return self.average() <= other.average()

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.average() == other.average()

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.average() > other.average()

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self.average() >= other.average()


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'


def average_hw_for_course(students, course):
    grades = [g for s in students if course in s.grades for g in s.grades[course]]
    return sum(grades) / len(grades) if grades else 0


def average_lecture_for_course(lecturers, course):
    grades = [g for lect in lecturers if course in lect.grades for g in lect.grades[course]]
    return sum(grades) / len(grades) if grades else 0


# Полевые испытания

stud_a = Student('Ruoy', 'Eman', 'м')
stud_a.courses_in_progress += ['Python', 'Git']
stud_a.finished_courses += ['Введение в программирование']

stud_b = Student('Олег', 'Тиньков', 'м')
stud_b.courses_in_progress += ['Python', 'Git']
stud_b.finished_courses += ['Введение в программирование']

lect_a = Lecturer('А', 'Б')
lect_a.courses_attached += ['Python', 'Git']

lect_b = Lecturer('В', 'Д')
lect_b.courses_attached += ['Python', 'Git']

rev_a = Reviewer('Иван', 'Иванов')
rev_a.courses_attached += ['Python', 'Git']

rev_b = Reviewer('Пётр', 'Петров')
rev_b.courses_attached += ['Python', 'Git']

rev_a.rate_hw(stud_a, 'Python', 10)
rev_a.rate_hw(stud_a, 'Python', 9)
rev_a.rate_hw(stud_a, 'Git', 8)
rev_b.rate_hw(stud_b, 'Python', 7)
rev_b.rate_hw(stud_b, 'Git', 9)
rev_b.rate_hw(stud_b, 'Git', 10)

stud_a.rate_lecture(lect_a, 'Python', 10)
stud_a.rate_lecture(lect_a, 'Git', 9)
stud_b.rate_lecture(lect_a, 'Python', 8)
stud_b.rate_lecture(lect_b, 'Python', 7)
stud_b.rate_lecture(lect_b, 'Git', 6)

print(stud_a, end='\n\n')
print(stud_b, end='\n\n')
print(lect_a, end='\n\n')
print(lect_b, end='\n\n')
print(rev_a, end='\n\n')
print(rev_b, end='\n\n')

print(stud_a > stud_b)
print(stud_a <= stud_b)
print(lect_a >= lect_b)
print(lect_a == lect_b)

print(f'дз по Python: {average_hw_for_course([stud_a, stud_b], "Python")}')
print(f'дз по Git: {average_hw_for_course([stud_a, stud_b], "Git")}')
print(f'лекции по Python: {average_lecture_for_course([lect_a, lect_b], "Python")}')
print(f'лекции по Git: {average_lecture_for_course([lect_a, lect_b], "Git")}')
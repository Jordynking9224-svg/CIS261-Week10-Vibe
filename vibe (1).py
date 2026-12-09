# Dareeontay King
# CIS261
# WK10 VIBE Coding
# VIBE coding used AI prompts to build and refine this calculator.

from pathlib import Path

DATA_FILE = Path(__file__).resolve().with_name('student_grades.txt')


class Student:
    """Store a student record and calculate the grade from three scores."""

    def __init__(self, name, student_id, test1, test2, test3):
        self.name = name
        self.id = student_id
        self.test1, self.test2, self.test3 = test1, test2, test3
        self.average = (test1 + test2 + test3) / 3
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        for minimum, grade in [(90, 'A'), (80, 'B'), (70, 'C'), (60, 'D')]:
            if self.average >= minimum:
                return grade
        return 'F'

    def file_record(self):
        return (f'{self.name}|{self.id}|{self.test1:.2f}|{self.test2:.2f}|'
                f'{self.test3:.2f}|{self.average:.2f}|{self.grade}')


# AI-assisted input validation prevents invalid scores and broken file records.
def get_text(prompt):
    while True:
        value = input(prompt).strip()
        if value and '|' not in value:
            return value
        print('Enter a nonempty value without a pipe character.')


def get_score(prompt):
    while True:
        try:
            score = float(input(prompt))
            if 0 <= score <= 100:
                return round(score, 2)
        except ValueError:
            pass
        print('Enter a numeric score between 0 and 100.')


def add_student(students):
    name = get_text('Enter student name: ')
    while True:
        student_id = get_text('Enter student ID: ')
        if not any(s.id.casefold() == student_id.casefold() for s in students):
            break
        print('That student ID already exists.')
    scores = [get_score(f'Enter Test {i} score: ') for i in range(1, 4)]
    student = Student(name, student_id, *scores)
    students.append(student)
    print(f'Added {name}: Average {student.average:.2f}, Grade {student.grade}')


def display_students(students):
    if not students:
        print('No student records found.')
        return
    print(f"{'Name':25} {'ID':15} {'Test 1':>8} {'Test 2':>8} {'Test 3':>8} {'Average':>8} {'Grade':>5}")
    print('-' * 83)
    for s in students:
        print(f'{s.name:25} {s.id:15} {s.test1:8.2f} {s.test2:8.2f} {s.test3:8.2f} {s.average:8.2f} {s.grade:>5}')
    print(f'Total students: {len(students)}')


def view_student(students):
    student_id = get_text('Enter student ID: ')
    for student in students:
        if student.id.casefold() == student_id.casefold():
            display_students([student])
            return
    print(f'No student found with ID: {student_id}')


def search_students(students):
    name = get_text('Enter student name to search: ')
    matches = [s for s in students if s.name.casefold() == name.casefold()]
    if not matches:
        print(f'No student found with name: {name}')
        return
    display_students(matches)


def class_statistics(students):
    if not students:
        print('No student records available for statistics.')
        return
    highest = max(students, key=lambda s: s.average)
    lowest = min(students, key=lambda s: s.average)
    average = sum(s.average for s in students) / len(students)
    print(f'Class Average: {average:.2f}')
    print(f'Highest Average: {highest.average:.2f} ({highest.name})')
    print(f'Lowest Average: {lowest.average:.2f} ({lowest.name})')


# AI-assisted persistence uses the required seven-field pipe-delimited format.
def load_records():
    students = []
    try:
        with DATA_FILE.open(encoding='utf-8') as file:
            for number, line in enumerate(file, 1):
                if not line.strip():
                    continue
                try:
                    name, student_id, t1, t2, t3, _average, _grade = line.rstrip('\n').split('|')
                    scores = [float(t1), float(t2), float(t3)]
                    if not name.strip() or not student_id.strip() or not all(0 <= score <= 100 for score in scores):
                        raise ValueError('Invalid record')
                    if any(s.id.casefold() == student_id.casefold() for s in students):
                        raise ValueError('Duplicate ID')
                    students.append(Student(name, student_id, *scores))
                except ValueError:
                    print(f'Skipping invalid record on line {number}.')
        print(f'Loaded {len(students)} student record(s).')
    except FileNotFoundError:
        print('No saved records yet. Starting a new list.')
    except (OSError, UnicodeError) as error:
        print(f'Unable to load records: {error}')
        return None
    return students


def save_records(students):
    try:
        records = ''.join(student.file_record() + '\n' for student in students)
        DATA_FILE.write_text(records, encoding='utf-8')
        print(f'Saved {len(students)} student record(s) to file.')
        return True
    except OSError as error:
        print(f'Unable to save records: {error}')
        return False


def main():
    students = load_records()
    if students is None:
        return
    while True:
        print('\n' + '=' * 45)
        print('STUDENT GRADE CALCULATOR')
        print('1. Add New Student')
        print('2. View Student Record by ID')
        print('3. Display All Students')
        print('4. View Class Statistics')
        print('5. Search Student by Name')
        print('6. Save Records')
        print('7. Exit')
        choice = input('Select an option (1-7) or ESC: ').strip().upper()
        if choice == '1':
            add_student(students)
        elif choice == '2':
            view_student(students)
        elif choice == '3':
            display_students(students)
        elif choice == '4':
            class_statistics(students)
        elif choice == '5':
            search_students(students)
        elif choice == '6':
            save_records(students)
        elif choice in ('7', 'ESC', '\x1b'):
            if save_records(students):
                print('Thank you for using Student Grade Calculator!')
                break
        else:
            print('Invalid choice. Select 1-7 or ESC.')


if __name__ == '__main__':
    main()

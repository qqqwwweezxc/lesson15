from .group_full_exception import GroupFullException



class Group:

    def __init__(self, number):
        self.number = number
        self.group = set()

    def add_student(self, student):
        if len(self.group) >= 10:
            raise GroupFullException('Невозможно добавить студента.', self.number)
        self.group.add(student)

    def delete_student(self, last_name):
        student_for_delete = self.find_student(last_name)
        if student_for_delete:
            self.group.remove(student_for_delete)
        else:
            print(f'Студента с фамилией {last_name} не найденно.')
            


    def find_student(self, last_name):
        for student in self.group:
            if student.last_name == last_name:
                return student
        return None

    def __str__(self):
        all_students = "\n".join(str(student) for student in self.group)
        return f'Number: {self.number}\n{all_students}'
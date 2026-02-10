'''
Модифікуйте клас Група (завдання минулої лекції) так, щоб при спробі додавання до групи більше 
10-ти студентів, було порушено виняток користувача.

Таким чином потрібно створити ще й виняток користувача для цієї ситуації. Та обробити його поза 
межами класу. Тобто. потрібно перехопити цей виняток, при спробі додавання 11-го студента
'''

class GroupFullException(Exception):
    def __init__(self, error_message, group_name):
        self.error_message = error_message
        self.group_name = group_name
    
    def __str__(self):
        return f'Группа {self.group_name} полная. {self.error_message}'   
    
    

class Human:

    def __init__(self, gender, age, first_name, last_name):
        self.gender = gender
        self.age = age
        self.first_name = first_name
        self.last_name = last_name

    def __str__(self):
        return f'Имя и фамилия: {self.first_name} {self.last_name}, пол: {self.gender}, возраст: {self.age}.'

class Student(Human):

    def __init__(self, gender, age, first_name, last_name, record_book):
        super().__init__(gender, age, first_name, last_name)
        self.record_book = record_book

    def __str__(self):
        return f'Имя и фамилия: {self.first_name} {self.last_name}, пол: {self.gender}, возраст: {self.age}, группа: {self.record_book}.'

    def __hash__(self):
        return hash((self.last_name, self.record_book))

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

st1 = Student('Male', 30, 'Steve', 'Jobs', 'AN142')
st2 = Student('Female', 25, 'Liza1', 'Taylor1', 'AN145')
st3 = Student('Female', 25, 'Liza2', 'Taylor2', 'AN145')
st4 = Student('Female', 25, 'Liza3', 'Taylor3', 'AN145')
st5 = Student('Female', 25, 'Liza4', 'Taylor4', 'AN145')
st6 = Student('Female', 25, 'Liza5', 'Taylor5', 'AN145')
st7 = Student('Female', 25, 'Liza6', 'Taylor6', 'AN145')
st8 = Student('Female', 25, 'Liza7', 'Taylor7', 'AN145')
st9 = Student('Female', 25, 'Liza8', 'Taylor8', 'AN145')
st10 = Student('Female', 25, 'Liza9', 'Taylor9', 'AN145')
st11 = Student('Female', 25, 'Liza10', 'Taylor10', 'AN145')

gr = Group('PD1')

try:
    gr.add_student(st1)
    gr.add_student(st2)
    gr.add_student(st3)
    gr.add_student(st4)
    gr.add_student(st5)
    gr.add_student(st6)
    gr.add_student(st7)
    gr.add_student(st8)
    gr.add_student(st9)
    gr.add_student(st10)
    # gr.add_student(st11)

except GroupFullException as error:
    print(error)
except Exception as error:
    print(error)


from .human import Human

class Student(Human):

    def __init__(self, gender, age, first_name, last_name, record_book):
        super().__init__(gender, age, first_name, last_name)
        self.record_book = record_book

    def __str__(self):
        return f'Имя и фамилия: {self.first_name} {self.last_name}, пол: {self.gender}, возраст: {self.age}, группа: {self.record_book}.'
    
    def __hash__(self):
        return hash((self.last_name, self.record_book))
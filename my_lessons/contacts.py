# создать телефонную книгу с сохранением в файл txt
# добавление
# изменение контакта
# удаление
# поиск по имени

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(BASE_DIR, 'contacts.txt')

def all_contacs():
    contacts = {}
    if os.path.exists(FILENAME):
        with open(FILENAME, 'r') as file:
            for line in file:
                name, phone = line.strip().split('|')
                contacts[name] = phone
    return contacts

def save_contacts(contacts):
    with open(FILENAME, 'w') as file:
        for name, phone in contacts.items():
            file.write(f'{name} | {phone}\n')

def add_contact(contacts):
    name = input('Введите имя: ')
    if name in contacts:
        print(f'Контакт с именем "{name}" уже существует.')
        return
    phone = input('Введите номер телефона: ')
    contacts[name] = phone
    save_contacts(contacts)
    print('Контакт добавлен!')

def change_contact(contacts):
    name = input('Введите имя контакта для изменения: ')
    if name not in contacts:
        print('Контакта с таким именем не найденно.')
        return
    phone = input('Введите новый номер телефона: ')
    contacts[name] = phone
    save_contacts(contacts)
    print('Контакт обновлен')

def delete_contact(contacts):
    name = input('Введите имя контакта для удаления: ')
    if name not in contacts:
        print('Контакта с таким именем не найденно.')
        return
    del contacts[name]
    save_contacts(contacts)
    print('Контакт удален!')

def search_contact(contacts):
    name = input('Введите имя контакта для поиска: ')
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:
        print('Контакта с таким именем не найденно.')
        
def main():
    contacts = all_contacs()
    while True:
        print('\nТелефонная книга')
        print("1. Добавить контакт")
        print("2. Изменить контакт")
        print("3. Удалить контакт")
        print("4. Поиск контакта")
        print("5. Показать все контакты")
        print("0. Выход")
        choice = input("Выберите действие: ")

        match choice:
            case '1':
                add_contact(contacts)
            case '2':
                change_contact(contacts)
            case '3':
                delete_contact(contacts)
            case '4':
                search_contact(contacts)
            case '5':
                if contacts:
                    for name, phone in contacts.items():
                        print(f'{name} | {phone}')
                else:
                    print('Контактов нет.')
            case '0':
                print('Выход...')
                break
            case _:
                print('Невернный выбор')

main()
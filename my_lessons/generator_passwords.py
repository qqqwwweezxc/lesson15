'''
Описание проекта: программа генерирует заданное количество паролей и включает в себя умную настройку 
на длину пароля, а также на то, какие символы требуется в него включить, а какие исключить.
'''

import random

digits = '0123456789'
lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
punctuation = '!#$%&*+-=?@^_.'

chars = ''
def is_valid(num):
    return num.isdigit()

count = input(f'Укажите количество паролей для генерации: ')
while not is_valid(count):
    print('Введи только число!')
    count = input(f'Укажите количество паролей для генерации: ')
count = int(count)
length = input(f'Укажите длину одного пароля: ')
while not is_valid(length):
    print('Введи только число!')
    count = input(f'Укажите длину одного пароля: ')
length = int(length)
add_digits = input(f'Включать ли цифры {digits}? (Да/Нет)\nВведи тут: ').lower().strip()
add_uppercase = input(f'Включать ли прописные буквы {uppercase_letters}? (Да/Нет)\nВведи тут: ').lower().strip()
add_lowercase = input(f'Включать ли строчные буквы {lowercase_letters}? (Да/Нет)\nВведи тут: ').lower().strip()
add_punctuation = input(f'Включать ли символы {punctuation}? (Да/Нет)\nВведи тут: ').lower().strip()
remove_badsymbols = input(f'Исключать ли неоднозначные символы il1Lo0O? (Да/Нет)\nВведи тут: ').lower().strip()

if add_digits == 'да':
    chars += digits
if add_uppercase == 'да':
    chars += uppercase_letters
if add_lowercase == 'да':
    chars += lowercase_letters
if add_punctuation == 'да':
    chars += punctuation
if remove_badsymbols == 'да':
    for c in 'il1Lo0O':
        chars = chars.replace(c, '')

def generate_password(length, chars):
    password = ''
    for i in range(length):
        password += random.choice(chars)
    return password
    
print('Готовые пароли: ')
for _ in range(int(count)):
    print(generate_password(int(length), chars))



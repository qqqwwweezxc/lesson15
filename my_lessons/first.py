# # объявление функции
# def is_palindrome(text):
#     ignore = " ,.!?-"
#     cleaned = ""

#     for ch in text.lower():
#         if ch not in ignore:
#             cleaned += ch

#     return cleaned == cleaned[::-1]

# # считываем данные
# txt = input()

# # вызываем функцию
# print(is_palindrome(txt))


# # объявление функции
# def is_one_away(word1, word2):
#     if len(word1) != len(word2):
#         return False
#     else:
#         count = 0
#         for i in range(len(word1)):
#             if word1[i] != word2[i]:
#                 count += 1
#         if count == 1:
#             return True
#         else:
#             return False


# # считываем данные
# txt1 = input()
# txt2 = input()

# # вызываем функцию
# print(is_one_away(txt1, txt2))



# # объявление функции
# def convert_to_python_case(text):
#     s = text[0].lower()
#     for i in text[1:]:
#         if i.isupper():
#             s = s + '_' + i.lower()
#         else:
#             s += i
        
#     return s
        

# # считываем данные
# txt = input()

# # вызываем функцию
# print(convert_to_python_case(txt))

# # объявление функции
# def is_prime(num):
#     if num <= 1:
#         return False
#     for i in range(2, int(num ** 0.5) + 1):
#         if num % i == 0:
#             return False
#     return True


# # считываем данные
# # n = int(input())

# # вызываем функцию
# # print(is_prime(n))

# def get_next_prime(num):
#     next_num = num + 1
#     while not is_prime(next_num):
#         next_num += 1
#     return next_num

# # считываем данные
# n = int(input())

# # вызываем функцию
# print(get_next_prime(n))

# его длина не менее 8 символов; 
# он содержит как минимум одну заглавную букву (верхний регистр); 
# он содержит как минимум одну строчную букву (нижний регистр);
# он содержит хотя бы одну цифру.

# # объявление функции
# # v1
# def is_password_good(password):
#     if len(password) < 8:
#         return False

#     has_upper = False
#     has_lower = False
#     has_digit = False

#     for ch in password:
#         if ch.isupper():
#             has_upper = True
#         elif ch.islower():
#             has_lower = True
#         elif ch.isdigit():
#             has_digit = True

#     return has_upper and has_lower and has_digit

# # v2

# def is_password_good(password):
#     return (
#         len(password) >= 8
#         and any(ch.isupper() for ch in password)
#         and any(ch.islower() for ch in password)
#         and any(ch.isdigit() for ch in password)
#     )
# # считываем данные
# txt = input()

# # вызываем функцию
# print(is_password_good(txt))

# # объявление функции
# def is_correct_bracket(text):
#     count = 0

#     for i in text:
#         if i == '(':
#             count += 1
#         else:
#             count -= 1
#         if count == -1:
#             break

#     return count == 0

# # считываем данные
# txt = input()

# # вызываем функцию
# print(is_correct_bracket(txt))


# # объявление функции
# def is_prime(num):
#     if num <= 1:
#         return False
#     for i in range(2, int(num ** 0.5) + 1):
#         if num % i == 0:
#             return False
#     return True


# def is_valid_password(password):
#     parts = password.split(':')

#     # пароль должен состоять ровно из трёх частей
#     if len(parts) != 3:
#         return False

#     a, b, c = parts

#     # все части должны быть натуральными числами
#     if not (a.isdigit() and b.isdigit() and c.isdigit()):
#         return False

#     a, b, c = int(a), int(b), int(c)

#     # a — палиндром
#     if str(a) != str(a)[::-1]:
#         return False

#     # b — простое число
#     if not is_prime(b):
#         return False

#     # c — чётное число
#     if c % 2 != 0:
#         return False

#     return True
    

# # считываем данные
# psw = input()

# # вызываем функцию
# print(is_valid_password(psw))


# # объявление функции
# def number_to_words(num):
#     units = {
#         1: 'один', 2: 'два', 3: 'три', 4: 'четыре', 5: 'пять',
#         6: 'шесть', 7: 'семь', 8: 'восемь', 9: 'девять'
#     }
    
#     teens = {
#         10: 'десять', 11: 'одиннадцать', 12: 'двенадцать',
#         13: 'тринадцать', 14: 'четырнадцать', 15: 'пятнадцать',
#         16: 'шестнадцать', 17: 'семнадцать', 18: 'восемнадцать',
#         19: 'девятнадцать'
#     }
    
#     tens = {
#         2: 'двадцать', 3: 'тридцать', 4: 'сорок',
#         5: 'пятьдесят', 6: 'шестьдесят',
#         7: 'семьдесят', 8: 'восемьдесят', 9: 'девяносто'
#     }
    
#     if num < 10:
#         return units[num]
#     elif 10 <= num < 20:
#         return teens[num]
#     else:
#         ten = num // 10
#         unit = num % 10
#         if unit == 0:
#             return tens[ten]
#         else:
#             return tens[ten] + ' ' + units[unit]

# # считываем данные
# n = int(input())

# # вызываем функцию
# print(number_to_words(n))

# def get_month(language, number):
#     english_mounthes = {
#         1: 'january', 2: 'february', 3: 'march', 4: 'april',
#         5: 'may', 6: 'june', 7: 'july', 8: 'august', 9: 'september',
#         10: 'october', 11: 'november', 12: 'december'

#     }
#     russian_mounthes = {
#         1: 'январь', 2: 'февраль', 3: 'март', 4: 'апрель', 5: 'май',
#         6: 'июнь', 7: 'июль', 8: 'август', 9: 'сентябрь', 
#         10: 'октябрь', 11: 'ноябрь', 12: 'декабрь'
#     }

#     if language == 'ru':
#         return russian_mounthes[number]
#     elif language == 'en':
#         return english_mounthes[number]

# language = input()
# number = int(input())

# print(get_month(language, number))

# # объявление функции
# def is_pangram(text):
#     alpha = 'abcdefghijklmnopqrstuvwxyz'
#     for i in alpha:
#         if i not in text.lower():
#             return False
#     return True
# # считываем данные
# text = input()

# # вызываем функцию
# print(is_pangram(text))

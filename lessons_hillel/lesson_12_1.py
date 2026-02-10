# Ваше завдання написати функцію, яка прочитає заданий файл, очистить текст від html-тегів і запише 
# цей текст в інший файл.
# html-тег завжди починається з "<" і закінчується на ">" тобто. потрібно видалити ці символи та все, 
# що між ними.
# Функція отримує на вхід два параметри – ім'я файлу, який потрібно очистити, та ім'я файлу, куди потрібно 
# записати очищений текст. Ім'я файлу, куди потрібно писати, можна задати за замовчуванням.
# Приклади файлів у вкладенні – файл який потрібно очистити (draft.html) та приклад файлу, який може 
# вийти на виході з очищеним текстом (cleaned.txt). Файл draft.html необхідно скачати і покласти поряд з 
# файлом, де буде вирішення цієї домашки.
# Додаткове завдання для тих, хто захоче ускладнити рішення - спробуйте прибрати рядки, в яких немає 
# інформації.


import codecs 
import re
import os

def delete_html_tags(html_file, result_file='cleaned.txt'):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    html_path = os.path.join(base_dir, html_file)

    with codecs.open(html_path, 'r', 'utf-8') as file:
        result = []
        for line in file:
            text_list = re.findall(r">(.+?)</", line)
            if text_list:
                result.extend(text_list)

    if result:
        result_path = os.path.join(base_dir, result_file)
        with open(result_path, 'w', encoding='utf-8') as new_file:
            new_file.write('\n'.join(result))

delete_html_tags('draft.html', 'cleaned.txt')
alphabet_russian = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
alphabet_english = 'abcdefghijklmnopqrstuvwxyz'

def caesar(text, shift):
    result = ''
    for ch in text:
        low = ch.lower()
        if low in alphabet_russian:
            i = alphabet_russian.index(low)
            new_char = alphabet_russian[(i + shift) % len(alphabet_russian)]
            result += new_char.upper() if ch.isupper() else new_char
        else:
            result += ch
    return result

def caesar_english(text, shift):
    result = ''
    for ch in text:
        low = ch.lower()
        if low in alphabet_english:
            i = alphabet_english.index(low)
            new_char = alphabet_english[(i + shift) % len(alphabet_english)]
            result += new_char.upper() if ch.isupper() else new_char
        else:
            result += ch
    return result


text = "Sgd fqzrr hr zkvzxr fqddmdq nm sgd nsgdq rhcd ne sgd edmbd."
print(caesar_english(text, -25))

def count_by_letter(words, letter):
    a = 0
    for word in words:#перебирает элементы списка
        if word[0].lower() == letter.lower():#Берем первую букву слова и сравниваем с заданной 
            a += 1
    return a
def longest_word(words):
    if not words:#Для случач еслт список пуст
        return ""
    b = words[0]#Заем ей значения первого слова
    for word in words:
        if len(word) > len(b):
            b = word
    return b
#Список 1
words = ["Море", "мост", "лес", "машина", "Маяк"]
letter = "м"
print("Количество:", count_by_letter(words, letter))
print("Самое длинное:", longest_word(words))
#Список 2
words = ["кот", "дом", "сон"]
letter = 'с'
print("Количество:", count_by_letter(words, letter))
print("Самое длинное:", longest_word(words))
#Пустой список
words = []
print("Количество:", count_by_letter(words, letter))
print("Самое длинное:", longest_word(words))
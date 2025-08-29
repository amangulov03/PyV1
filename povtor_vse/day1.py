# День 1 — Повторение базовых коллекций: list, dict, set

print("ЗАДАЧА 1 — Удаление и добавление в список")
fruits = ["apple", "banana", "cherry"]
# # Удали последний элемент
fruits.pop()
# # Добавь "grape" в конец
fruits.append('grape')
# # Добавь "orange" в начало
fruits.insert(0, 'orange')
print("Результат:", fruits)

print("\nЗАДАЧА 2 — Расширение и индексы")
numbers = [1, 2, 3]
# # Расширь список числами [4, 5, 6] одним действием
numbers.extend([4,5,6])
# # Выведи индекс числа 5
print(numbers.index(5))
print("Обновлённый список:", numbers)

# print("\nЗАДАЧА 3 — Частота слов в списке")
words = ["hi", "hello", "hi", "good", "hi", "hello"]
word_count = {}
# # Заполни словарь word_count: ключ — слово, значение — сколько раз встречается
for k in words:
    word_count[k] = words.count(k)

print("Словарь с количеством слов:", word_count)

# print("\nЗАДАЧА 4 — Объединение словарей")
a = {"name": "Alice", "age": 25}
b = {"city": "London", "age": 30}
# # Обнови словарь a значениями из b
a.update(b)
print("Результат после обновления a:", a)

# print("\nЗАДАЧА 5 — Множества и общие элементы")
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7]
# # Найди общие элементы между list1 и list2
l1_l2 = set(list1) & set(list2) 
# # Найди элементы, которые есть только в list1
l1 = set(list1) - set(list2)
print("Общие элементы:", l1_l2)
print("Только в list1:", l1)
# # День 2 — Условия, циклы, функции

# print("ЗАДАЧА 1 — Факториал числа")
# # Напиши функцию, которая принимает целое число и возвращает его факториал
# # Пример: factorial(5) -> 120
# def factorial(n):
#     fac = 0
#     for f in range(n+1):


# print(factorial(5))


print("\nЗАДАЧА 2 — Простое число")
# Напиши функцию, которая проверяет, является ли число простым
# Пример: is_prime(7) -> True, is_prime(8) -> False
def is_prime(n):
    if n >= 1: 
        for p in range(101):
           o = n % p
           if o == 0:
               return True 
           else:
               return False 
        

print(is_prime(7))
print(is_prime(8))


# print("\nЗАДАЧА 3 — Фильтр чётных чисел")
# # Напиши функцию, которая принимает список чисел и возвращает только чётные
# # Пример: filter_even([1,2,3,4]) -> [2,4]
# def filter_even(numbers):
#     pass  # Твой код здесь

# print(filter_even([1, 2, 3, 4, 5, 6]))


# print("\nЗАДАЧА 4 — *args и **kwargs")
# # Напиши функцию, которая принимает любое количество чисел через *args
# # и возвращает их сумму
# def sum_all(*args):
#     pass  # Твой код здесь

# print(sum_all(1, 2, 3, 4, 5))

# # Напиши функцию, которая принимает **kwargs с именем и возрастом
# # и печатает их в виде: "Name: Alice, Age: 30"
# def print_info(**kwargs):
#     pass  # Твой код здесь

# print_info(name="Alice", age=30)


# print("\nЗАДАЧА 5 — lambda, map, filter")
# # Используя lambda и map: увеличь каждый элемент списка на 10
# nums = [1, 2, 3, 4]
# # new_nums = ...

# # Используя lambda и filter: оставь только нечётные числа
# # odd_nums = ...

# # print("Плюс 10:", list(new_nums))
# # print("Нечётные:", list(odd_nums))
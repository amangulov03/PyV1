'========================== OOP ===================================='
# OOP - Object-orientated programing
# ООП - Обьектно ориентированное программирование (парадигма)

# class - это шаблон 
# object(instance, экземпляр) - это конечный продукт класса 

class Person:
    # переменные внутри класса (обьекта) - аттрибуты
    arms = 2
    legs = 2

    def __init__(self, name, age, prof):
        # __init__ - метод, который будет добавлять в обьект те аттрибуты, которые у всех обьектов разные 
        # self - ссылка на обьект, который только что создался 
        self.name = name
        self.age = age 
        self.prof = prof 
        pass

    # функции внутри класса (обьекта) - методы
    def walk(self):
        print(f'{self.name},ходит')

    def swim(self):
        print(f'{self.name} плавает')


obj1 = Person('Katana', 21, 'dev')
obj2 = Person('Nick', 21, 'dev')
obj3 = Person('Laura', 20, 'senior')

obj1.walk()
obj2.swim()
obj3.swim()

print(obj1.arms)
print(obj1.name)
print(obj3.name)
print(obj2.age)


print(obj2.legs)    

class Calc:
    def add(self, a, b):
        return a + b 
    
    def dif(self, a, b):
        return a - b 
    
    def div(self, a, b):
        return a / b 
    
    def mult(self, a, b):
        return a * b 
    
cals = Calc()

print(cals.add(4, 5))
print(cals.dif(10, 5))
print(cals.div(4, 5))
print(cals.mult(10, 5))
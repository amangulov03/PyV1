'=============== SOLID =================='
# SOLID - это аббревиатура для набора принципов проектирования, созданных для разработки программного обеспечения при помощи обьекто-ориентированных языков.
# 
# Принципы SOLID направлены на содействие разработки более простого, надежного и обновляемого кода
# 
# S (SRP)
# 1. Single Rdsponibility Principle
# Принцип единственной обязанности
# Принцип единственной обязанности требует того, чтобы один класс выполнял одну работу (Т.е не надо создавать огромный класс который делает все)
# 
# О(ОСР)
# 2. Open-Cloced Principle
# Принцип открытости/закрытости
# Программные сущности (классы, модули, функции) должны быть открыты для расширения, но закрыты для модификации 

# Неправильный код
class Dicount:
    def __init__(self, customer, price):
        self.customer = customer
        self.price = price

    def get_discount(self):
        if self.customer == 'simple':
            return '10%'
        elif self.customer == 'vip':
            return '20%'
        elif self.customer == 'premium':
            return '50%'
        # Позже добавляем модификацию 
        elif self.customer == 'premium++':
            return '70%'

# Правильный код
class Dicount: 
    def __init__(self, customer, price):
        self.customer = customer
        self.price = price
    
class SimpleDiscount(Dicount):
    def get_discount(self):
        return f'{self} - 10%'
    
class VipDiscount(Dicount):
    def get_discount(self):
        return f'{self} - 20%'

class PremiumDiscount(Dicount):
    def get_discount(self):
        return f'{self} - 50%'
    
class PremiumPlusDiscount(Dicount):
    def get_discount(self):
        return f'{self} - 70%'

# L(LSP)    
# 3. Liskov Substitution Principle
# Принцип подстановки Лисков
# Главная идея в том что для любого класса клиент должен иметь возможность использовать любой подкласс этого класса, не замечая разницы между ними. Это означает что клиент полностью изолирован и не подозревает об изменениях в иерархии классов

# class Animal:
#     def __init__(self, attrs):
#         self.attrributes = attrs

#     def eat(self):
#         print('Вкусно!')

# class Cat(Animal):
#     def eat(self, amount = 0.1):
#         if amount > 0.3:
#             print('Кошка сьеала много')

#         else:
#             print('Кошке вкусно!')

# class Dog(Animal):
#     def eat(self):
#         print('Собаке вкусно!')

# pluto = Dog({'name': 'Pluto', 'age': 3})
# goofy = Dog({'name': 'Goofy', 'age': 2})
# buttons = Cat(('Mr.Buttons', 4))

# animals = (pluto, goofy, buttons)

# for animal in animals:
#     if animal.attrributes['age'] > 2:
#         print(animal.attrributes['name'])
        

# I (ISP)
# Interface Segregation Principle
# Принцип разделения интерфейсов
# Создавайте тонкие интерфейсы, которые ориентированы на клиента, клиент не должен зависеть от интерфейсов (или же методов которые не используются). Этот принцип устраняет недостатки реализации больших интерфейсов

class Creature:
    def __init__(self, name):
        self.name = name
    def swim(self):
        ...
    def walk(self):
        ...
    def talk(self):
        ...

class Human(Creature):
    def __init__(self, name):
        super().__init__(name)
    def swim(self):
        print(f'{self.name} - Умеет плавать')
    def walk(self):
        print(f'{self.name} - Умеет ходить')
    def talk(self):
        print(f'{self.name} - Умеет говорить')   

class Fish(Creature):
    def __init__(self, name):
        super().__init__(name)
    def swim(self):
        print(f'{self.name} - Умеет плавать')
    
class Cat(Creature):
    def __init__(self, name):
        super().__init__(name)
    def swim(self):
        print(f'{self.name} - Умеет плавать')
    def walk(self):
        print(f'{self.name} - Умеет ходить')  

# human = Human('John Smith')
# human.talk()
# human.swim()
# human.walk()

# fish = Fish('Nemo')
# fish.swim()
# fish.walk()
# fish.talk()

# cat = Cat('Tom')
# cat.talk()
# cat.swim()
# cat.walk()

class SwimInterface:
    def swim(self):
        ...
class WalkInterface:
    def walk(self):
        ...
class TalkInterface:
    def talk(self):
        ...

class Human(SwimInterface, WalkInterface, TalkInterface):
    def __init__(self, name):
        self.name = name
    def swim(self):
        print(f'{self.name} - Умеет плавать')
    def walk(self):
        print(f'{self.name} - Умеет ходить')
    def talk(self):
        print(f'{self.name} - Умеет говорить') 

human2 = Human('John Smith 2')
human2.swim()

# D (DIP)
# Dependecy Inversion Principle
# Принцип инверсии зависимостей
# Зависимость должна быть от абстракции а не от конкретики.
# Модули верхних уровней не должны зависеть от модулей нижних уровней. Классы и верхних. и нижних уровней должны зависеть от одних и тех же абстраций. Абстракции не должны зависеть от деталей. Детали должны зависеть от абстракций

  

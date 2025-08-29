'================================= Полиформизм ====================================='
# полиформизм это принцип ООП, в котором в разных классах методы называются одинаково, но реализация разная (один интерфейс - разный функционал)

class Dog:
    def voise(self):
        print('гав-гав')

class Cat:
    def voise(self):
        print('мяу-мяу')

class Duck:
    def voise(self):
        print('кря-кря')

objects = [Dog(), Cat(), Duck(), Cat()]

for obj in objects:
    obj.voise()

    
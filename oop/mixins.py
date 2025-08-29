'=================== Миксины ========================'
# Миксины - это классы, которые будут использоваться для наследования. Но от миксинов не создаются обьекты. Классы помощники.

class FlyMixin:
    def fly(self):
        print('я могу летать')

class WalkMixin:
    def walk(self):
        print('я могу ходить')

class SwimMixin:
    def swim(self):
        print('я могу плавать')

class Human(WalkMixin, SwimMixin):
    name = 'человек'

    def talk(self):
        print('я могу говорить')
    
class Fish(SwimMixin):
    name = 'Рыба'

class Duck(WalkMixin, SwimMixin, FlyMixin):
    name = 'Утка'

objects = [Human(), Fish(), Duck()]
for obj in objects:
    attrs = ['fly', 'swim', 'walk', 'talk']
    print(obj.name)
    for attr in attrs:
        if hasattr(obj, attr):
            method = getattr(obj, attr)
            method()

obj = Human()

setattr(obj, 'name', 'katana')
print(dir(obj))
print(obj.name)

setattr(obj, 'telephone_number', '999683847837')
print(dir(obj))
print(obj.telephone_number)

# hasattr - Функция, которая принимает обьект и название атрибута. Возвращает True, если у обьекта есть такой атрибут(метод)
# getattr - функция, которая принимает обьекты и названия аттрибута. возвращает значение аттрибута(метод)
# setattr - функция, которая принимает обьект, название аттрибута и значение для этого аттрибута. Добавляет в обьект новый аттрибут или перезаписывает одноименный аттрибут 


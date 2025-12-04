'''Oop----obyektga yonaltirilgan dasturlash---
---katta hajmdagi malumotlarni bolaklarga bolib ular ustida ishlash imkoniyatini beradi
class obyektni yasab beradigan shablon
dekorator--ozidan keyingi birinchi funksiyani oziga parametr sifatida oladi
undan oldin va undan keyin nimadir qilishimiz mumkin. yani funkiya ishlashidan oldin nimadir qilishimiz mumkin va funksiya ishlagandan keyin nimadir qilishimiz mumkin'''

'''constructorlar:  __init__ '''
'''classdan obyekt olingan vaqtda avtomatik tarzda chaqiriladigan funksiya constructorlar deyiladi
   3ta holati bor'''


# 1:(default)
# class car:
#     def rangi(self):
#         return 'oq'
# car1 = car()
# car1.rangi()
# print(car1.rangi())

# 2;(parametrli)
# class car:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year
#     def rangi(self):
#         return 'oq'
#
# car1=car('kkkk','kkkk',9999)
# car1.rangi()

# 3;(parametrsiz)
# class car:
#     def __init__(self):
#         self.color = 'red'
#     def rangi(self):
#         return 'oq'
#
# car1 = car()
# car1.rangi()

'''class methodlar'''
'''class ichiga 3xil asosiy metodlar yoziladi
   1:instance_method
   2:class_method
   3:static_method
'''

# 1:instance_method
'''oziga default parametr sifatida selfni oladi va classdan olingan obyektning malumotlari bilan ishlaydi'''
class Car1:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model

    def display_info(self):
        print(f'Brand: {self.brand} model: {self.model}')

car1=Car1('bmw','model1')
car2=Car1('bmw','model2')
baza=[car1,car2]

def view_car(s:list):
    for item in s:
        item.display_info()
# view_car(baza)


# 2: class_method
'''oziga parametr sifatida clsni oladi. ozgaruvchilar bilan ishlaydi'''
class Car:
    total_cars=0

    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
        Car.total_cars+=1

    @classmethod
    def get_total_cars(cls):
        return f'total cars: {cls.total_cars}'

    def get_total(self):
        return self.total_cars


class Student:
    a=2
    b=3
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def info(self):
        print(f'Name: {self.name} age: {self.age}')
    @classmethod
    def add(cls):
        print(cls.a+cls.b)


# 3:static_method
'''obyektning parametrlariga va class veriable(ozgaruvchi) lariga bogliq emas. self va clsni qabul qilmaydi'''
class MathUtils:
    @staticmethod
    def add(a,b):
        return a+b

    @staticmethod
    def sum(a:list):
        return sum(a)
ob=MathUtils()


'''1.classni tshuntirish
2.konstruktor 
3.class metod 
4.vorislik
5.polymorpthizm 
6.inkapsulation private.public.protected
7.aksis modifayllar
8.gettr-settr
9.property
10.abstract class
11abstract metod'''

'''1:constructor
2:class metodlar 3ta 
3:polymorphism 
4:public protected publish har bir hususiyatiga uchun gettr settr funksiyalar yozish (encapsulation)
 5:abstract class ichida 4ta abstract metod. 2ta voris classda abstract metod aniqlansin
'''


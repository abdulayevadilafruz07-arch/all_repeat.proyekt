'''encapsulation---obyekt ichidagi malumotlarni yashiradi va ularga maxsus metodlar orqali kirishga ruxsat beradi'''
'''public protected publish har bir hususiyatiga uchun gettr settr funksiyalar yozish (encapsulation)
'''

'''1:public---barchaga ochiq,istagan joyda oqish va ozgartirish mumkin
   2:protected---bir dona pastki chiziqcha bn yoziladi,  tashqaridan ozgartirish mumkin (lekin tavsiya etilmaydi),faqat class va undan meros olgan klasslarda ishlatilish kerak
   3:private---ikki pastki chiziqcha bn yoziladi, buni tashqaridan bevosita ozgartirib bolmaydi,faqat oz klass ichida korinadi, meros olgan classlarda ham korinmaydi'''

'''getter--qiymatni olish uchun metod. ozgaruvchini xavfsiz oqiydi
   setter--qiymatni ornatish uchun metod. ozgaruvchini xavfsiz ozgartiradi
   property---getter-setterni xuddi oddiy xususiyatdek ishlatishga imkon beradi
   Aksess modifayyerlar---oopda obyekt ichidagi malumotlarga kirish darajasini belgilovchi qoidalar
   pythoda 3ta access modifier mavjud---public,protected,private'''

'''propertysiz yozish. private'''
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.__age = age
#
#     def get_age(self):
#         return self.__age
#
#     def set_age(self, value):
#         if value>=0:
#             self.__age = value
#         else:
#             print('error')

# getter
# p=Person('person1',11)
# print(p.get_age())

# setter
# p.set_age(20)
# print(p.get_age())


# 1:public
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age


# 2:protected
# class Person:
#     def __init__(self, age):
#         self._age = age
#
#     @property
#     def age(self):
#         return self._age

#     @age.setter
#     def age(self, value):
#         if value>=0:
#             self._age = value
#         else:
#             print("musbat bolishi kerak")

# 3:private
# class Bank:
#     def __init__(self,balance):
#         self.__balance = balance
#
#     @property
#     def balance(self):
#         return self.__balance
#
#     @balance.setter
#     def balance(self,amount):
#         if amount>=0:
#             self.__balance = amount
#         else:
#             print("xato")

# getter
# b=Bank(100)
# print(b.balance)

# setter
# b.balance=200
# print(b.balance)

# xatolik
# b.balance=-10
# print(b.balance)

'''oop ni 4chi ustuni Abstraction--(mavhumlik-mavjud emas)
abstraction class lardan obyekt olinmaydi
 ular class larning strukturasini belgilab beradi
 abstract class lardan voris olinadi lekin obyektlari bolmaydi
 abstract class ning sub classlari boladi
 abstract yani super class sub classning ichida qanday funksiyalar bolishi kerakligini belgilab beradi
 abstract classlar shablon classlar hisoblanadi
 abstract classni ichida abstract metodlari boladi
 abstract metodlar--mavhum metodlar faqat nomi boladi abstract metodlar overrayt qilingan(super classni oziga moslashtirish) bolishi kerak
 abstract class icidagi abstract metodlar undan voris olgan sub classlarda aniqlanishi shart
 abstract class uni ichida abstract metodi boladi ular mavhum boladi ulardan obyekt olinmaydi ulardan faqat voris olinadi
 MASALAN>>>>>>>>>>>'''

# from abc import ABC, abstractmethod
# '''Abstract Base Class'''
# class Transport(ABC):
#     @abstractmethod
#     def harakatlanish(self):
#         '''bu metod  '''
#         pass
#
#     @abstractmethod
#     def yoqilgi_turi(self):
#         '''yoqilgi turini aniqlovchi abstract metod'''
#         pass
#
# '''voris classlar'''
# class Mashina(Transport):
#     def harakatlanish(self):
#         return 'yolda yuradi'
#
#     def yoqilgi_turi(self):
#         return 'elektr'
#
# class Samolyot(Transport):
#     def harakatlanish(self):
#         return 'havoda uchadi'
#
#     def yoqilgi_turi(self):
#         return 'reaktiv yonilgi'



'''abstract class ichida 4ta abstract metod 2ta voris classda abstract metod aniqlansin
'''

from abc import ABC, abstractmethod
'''abstract base class'''
class Product(ABC):
    @abstractmethod
    def price(self):
        '>>>>>>>>>>>>>>>>>>>>>>>>>>>>..'
        pass

    @abstractmethod
    def color(self):
        '>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>'
        pass

    @abstractmethod
    def year(self):
        '>>>>>>>>>>>>>>>>>>>>>>>>>>>>'
        pass

'''voris classlar'''
class tv(Product):
    def price(self):
        return '100'
    def color(self):
        return 'black'
    def year(self):
        return '2025'


class phone(Product):
    def price(self):
        return '300'
    def color(self):
        return 'brown'
    def year(self):
        return '2024'

class book(Product):
    def price(self):
        return '400'
    def color(self):
        return 'white'
    def year(self):
        return '2023'







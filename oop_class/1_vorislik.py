'''classni ichiga obyektni xususiyatlarini va methodlar yozamiz
'''
'''vorislik'''
'''bir classning methodlarini va xususiyatlarini boshqa bir class oz ichida ishlata olish qobiliyati vorislik deyiladi
  vorislikni 5ta turi bor
  1:single inheritance
  2:multiple inheritance
  3:multilevel inheritance
  4:hierarchical inheritance
  5:hybrid inheritance
'''
# 1:single inheritance
class Parent:
    pass
    '''super class'''
class Child(Parent):
    '''sub class'''
    pass


# 2:multiple inheritance
class Parent1:
    pass
class Parent2:
    pass
class Child(Parent1,Parent2):
    pass

# 3:multilevel inheritance
class GrandParent:
    pass
class Parent(GrandParent):
    pass
class child(Parent):
    pass

# 4:hierarchical inheritance
class Parent:
    pass
class child1(Parent):
    pass
class child2(Parent):
    pass

# 5:hybrid inheritance
class Base:
    pass
class Parent1(Base):
    pass
class Parent2(Base):
    pass

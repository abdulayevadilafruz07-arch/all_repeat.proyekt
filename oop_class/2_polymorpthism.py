'''polymorpthizm'''
'''polymorpthizm bir methodning turli classlarda turlicha vazifa bajarishi
'''
class Product:
    def price(self):
        return 'some price'

class tv(Product):
    def price(self):
        return '100'

class phone(Product):
    def price(self):
        return '200'

p=[tv(),phone()]
for a in p:
    print(a.price())


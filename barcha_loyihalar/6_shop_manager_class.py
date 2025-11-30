
class Product:
    def __init__(self,title,price,year):
        self.title = title
        self.price = price
        self.year = year
        self.type=''



class Shop:
    def __init__(self,title,phone):
        self.title = title
        self.phone = phone
        self.baza=[]

    def add_water(self):
        title =input("title")
        price = input("price")
        year = input("year")
        p1 = Product(title,price,year)
        p1.type='water'
        self.baza.append(p1)


    def add_food(self):
        title =input("title")
        price = int(input("price"))
        year = int(input("year"))
        p1 = Product(title,price,year)
        p1.type='food'
        self.baza.append(p1)

    def view_all(self):
        for item in self.baza:
            if item.type == 'water':
                print(f"title: {item.title}, price: {item.price}, year: {item.year}")
            else:
                print(f"title: {item.title}, price: {item.price}, year: {item.year}")

            print(f"title: {item.title}, price: {item.price}, type: {item.type}")


    def update_water(self):
        if self.type == 'water':
            n_title = input("title")
            n_price = int(input("price"))
            n_year = int(input("year"))
            p1= Product(n_title,n_price,n_year)
            p1.type='water'


    # def update_food(self):
    #     shop1.view_all()
shop1=Shop("shop1","123445666")
shop1.update_water()

def shop_manager(shop:Shop):
    while True:
        kod=input("1. add water\n2. add food\n3. view all\n4. update water\n5. exit")
        if kod=='1':
            shop.add_water()
        elif kod=='2':
            shop.add_food()
        elif kod=='3':
            shop1.view_all()
        elif kod=='4':
            shop1.view_all()
            shop1.update_water()
        else:
            break
# shop_manager(shop1)








#
#
#
# class Product:
#     def __init__(self, title, prize, date,tugash_muddati, email, phone):
#         self.title = title
#         self.prize = prize
#         self.date = date
#         self.tugash_muddati = tugash_muddati
#         self.email = email
#         self.phone = phone
#
# product1=Product('wqef','wef','555467','thjhn','rthg','ekj')
# baza=[product1]
#
#
# def view_product(s:list):
#     for item in s:
#         print(f'title: {item.title}, prize: {item.prize}, date: {item.date}, tugash_muddati: {item.tugash_muddati}, email: {item.email}, phone: {item.phone} ')
#
#
#
# def add_product(s:list):
#     title = input('title: ')
#     prize = input('prize: ')
#     date = input('date: ')
#     tugash_muddati = input('tugash_muddati: ')
#     email = input('email: ')
#     phone = input('phone: ')
#     productw=Product(title, prize, date, tugash_muddati, email, phone)
#     s.append(productw)
# # view_product(baza)
# # add_product(baza)
#
#
#
# def manager(s:list):
#     while True:
#         kod=input('1. view product\n2. add product\n3. exit\n')
#         if kod=='1':
#             view_product(s)
#         elif kod=='2':
#             add_product(s)
#         else:
#             break
#
# manager(baza)

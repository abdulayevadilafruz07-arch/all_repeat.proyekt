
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

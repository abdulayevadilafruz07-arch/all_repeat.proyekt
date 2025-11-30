# Bankamat

import json
# karta={
#     "1111111111111111":{
#         "ism familiyasi":"abdullayeva dilafruz",
#         "parol":'1234',
#         "balans":1000,
#     }
#
#     }

def all_data():
    try:
        with open('dars1.json','r') as f:
            data=json.load(f)
            return dict(data)
    except:
        print("Fayl bosh")
        return False

def add_data(d:dict):
    data=all_data()
    if data:
        data.update(d)
        with open('dars1.json', 'w') as f:
            json.dump(data, f, indent=4)
    else:
        with open('dars1.json', 'w') as f:
            json.dump(d, f, indent=4)


'''<<Asosiy Funksiyalar>> '''

def yangi_karta():
    data=all_data()
    if not data:
        data={}
    seriya_raqami=input("16ta raqamdan iborat karta raqamini kiriting:").strip()
    if not seriya_raqami.isdigit() or len(seriya_raqami)!=16:
        print("karta raqami 16ta raqamdan iborat bolishi kerak!!!")
        return

    if seriya_raqami in data:
        print(" bu karta mavjud!")
        return

    ism=input("ism familiya kiriting:").title()
    parol=input("4 xonali parol yarating").strip()
    if not parol.isdigit() or len(parol)!=4:
        print("parol 4ta raqamdan iborat bolishi kerak!!!")
        return
    yangi_data={
        seriya_raqami:{
            "ism familiyasi":ism,
            "parol":parol,
            "balans":0,
        }
    }
    add_data(yangi_data)
    print(f"yangi karta yaratildi! {ism},sizning kartangiz: {seriya_raqami}")

# //////////////////////////////////////////////////////////////////////////////////////////////////////////////

def parol_tekshirish(karta):
    data=all_data()
    if not data or karta not in data:
        print("bunday karta topilmadi")
        return False

    parol=data[karta]["parol"]
    for i in range(3):
        kiritilgan=input("parolni kiriting:").strip()
        if kiritilgan==parol:
            print(f"parol togri! {data[karta]['ismi familiyasi']}")
            return True
        else:
            print("parol xato!")
    print("3 marta xato kiritdingiz! karta bloklandi.")
    return False

# //////////////////////////////////////////////////////////////////////////////////////////////////

def balans_korish(karta):
    data=all_data()
    print(f"sizning balansingiz: {data[karta]['balans']} som")

# ///////////////////////////////////////////////////////////////////////////////////////////////////////

def add_balance(karta):
    data=all_data()
    try:
        summa=int(input("qoshmoqchi bolgan summani kiriting="))
        data[karta]["balans"]+=summa
        add_data(data)
        print(f"{summa} som qoshildi. yangi balans: {data[karta]['balans']} som")
    except:
        print("notogri summa kiritildi")

# /////////////////////////////////////////////////////////////////////////////////////////////////////////

def pul_yechish(karta):
    data=all_data()
    try:
        summa=int(input("yechmoqchi bolgan summani kiriting="))
        balans=data[karta]["balans"]
        foiz=0.01
        komissiya=int(summa*foiz)
        jami=summa+komissiya
        if jami>balans:
            print("mablag yetarli emas")
        else:
            balans-=jami
            data[karta]["balans"]=balans
            add_data(data)
            print(f"{summa} som yechildi (komissiya {komissiya} som). yangi balans: {balans} som")
    except:
        print("xato kiritdingiz")

# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# //////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
'''<<<<<<<<MENU>>>>>>>>>>'''
def manager():
    print("===BANKAMAT DASTURI===")
    while True:
        print("""
1.karta bilan tizimga kirish
2.yangi karta yaratish
3.dasturdan chiqish
""")
        kod=input("tanlovni kiriting").strip()
        if kod=="1":
            karta=input("16ta raqamdan iborat karta raqamini kiriting:").strip()
            if parol_tekshirish(karta):

                while True:
                    print('''
============karta menusi=============
1. balansni korish
2. balansga pul qoshish
3. pul yechish
4  asosiy menyuga qaytish
''')
                    kod2=input("tanlovni kiriting").strip()
                    if kod2=="1":
                        balans_korish(karta)
                    elif kod2=="2":
                        add_balance(karta)
                    elif kod2=="3":
                        pul_yechish(karta)
                    elif kod2=="4":
                        print("asosiy menyuga qaytdingiz")
                        break
                    else:
                        print("notogri tanlov")
        elif kod=="2":
            yangi_karta()
        elif kod=="3":
            print("dastur yakunlandi")
            break
        else:
            print("notogri tanlov")

manager()

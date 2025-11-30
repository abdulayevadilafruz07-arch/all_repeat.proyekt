 # data={
#     'id1':{
#         'title':'1',
#         'price':'32',
#         'type':'phone',
#     },
#     'id2':{
#         'title':'1',
#         'size':'32',
#         'price':'100',
#         'type':'tv',
#     },
#     'id3':{
#         'title':'32',
#         'ram':8,
#         'cpu':12,
#         'type':'pc'
#     }
# }

# '''
# 3ta add product
# 3ta view,
# 3ta delete,
# 3ta update,
# all data(view)
# '''
#
# import json
#
# def all_data():
#     with open('dars1.json','r') as f:
#         try:
#             data=json.load(f)
#             return dict(data)
#         except:
#             print("fayl bosh")
#             return False
#
# def add_data(d:dict):
#     data=all_data()
#     if data:
#         data.update(d)
#         with open('dars1.json','w') as f:
#             json.dump(data,f,indent=4)
#     else:
#         with open('dars1.json','w') as f:
#             json.dump(d,f,indent=4)
#
# def add_phone():
#     id1=input("id1:")
#     title=input("nomini kiriting")
#     price=input("narxini kiriting>>  ")
#     storage=input("xotirasi>> ")
#     camera=input("kamera (px)>> ")
#
#     phone={
#         id1:{
#             "title":title,
#             "price":price,
#             "storage":storage,
#             "camera":camera,
#             "type":"phone"
#         }
#     }
#     add_data(phone)
#
# def add_tv():
#     id2=input("id2:")
#     title=input("nomini kiriting")
#     price=input("narxini kiriting>>  ")
#     size=input("size>> ")
#     dyum=input("dyum>> ")
#
#     tv={
#         id2:{
#             "title":title,
#             "price":price,
#             "size":size,
#             "dyum":dyum,
#             "type":"tv"
#         }
#     }
#     # add_data(tv)
#
# def add_pc():
#     id3=input("id3:")
#     title=input("nomini kiriting")
#     price=input("narxini kiriting>>  ")
#     ram=input("Ram>> ")
#     cpu=input("Cpu>> ")
#
#     pc={
#         id3:{
#             "title":title,
#             "price":price,
#             "ram":ram,
#             "cpu":cpu,
#             "type":"pc"
#         }
#     }
#     # add_data(pc)
#
#
# def view_phone():
#     data=all_data()
#     for key,value in data.items():
#         if value["type"]=="phone":
#             print(f"id:{key},Title: {value['title']},Price: {value['price']},Storage: {value['storage']},Camera: {value['camera']},Type: {value['type']}")
#
#
# def view_tv():
#     data=all_data()
#     for key,value in data.items():
#         if value["type"]=="tv":
#             print(f"id: {key}, Title: {value['title']}, Price: {value['price']},Size: {value['size']},Dyum: {value['dyum']},Type: {value['type']}")
#
#
# def view_pc():
#     data=all_data()
#     for key,value in data.items():
#         if value["type"]=="pc":
#             print(f"id: {key}, Title:{value['title']},Price:{value['price']},Ram:{value['ram']},Cpu:{value['cpu']},Type:{value['type']}")
#
#
# def add_(data:dict):
#     with open('dars1.json','w') as f:
#         json.dump(data,f,indent=4)
#
# def delete_phone():
#     view_phone()
#     id=input("ochirmoqchi bolgan phone id si:")
#     data=all_data()
#     data.pop(id)
#     add_(data)
#
# def delete_tv():
#     view_tv()
#     id=input("ochirmoqchi bolgan tv id si:")
#     data=all_data()
#     data.pop(id)
#     add_(data)
#
# def delete_pc():
#     view_pc()
#     id=input("ochirmoqchi bolgan pc id si:")
#     data=all_data()
#     data.pop(id)
#     add_(data)
#
# def update_phone():
#     view_phone()
#     id=input("Update id:")
#     field={
#         "1": "title",
#         "2": "price",
#         "3": "storage",
#         "4": "camera",
#     }
#     f_type=input(f"{field}")
#     new_field=input("yangi qiymat kiriting>> ")
#     if f_type in field:
#         data=all_data()
#         data[id][field[f_type]]=new_field
#         add_(data)
#
# def update_tv():
#     view_pc()
#     id=input("Update id:")
#     field={
#         "1": "title",
#         "2": "size",
#         "3": "price",
#         "4": "dyum"
#     }
#     f_type=input(f"{field}")
#     new_field=input("yangi qiymat kiriting>> ")
#     if f_type in field:
#         data=all_data()
#         data=[id][field[f_type]]=new_field
#         add_(data)
#
# def update_pc():
#     view_pc()
#     id=input("Update id:")
#     field={
#         "1": "title",
#         "2": "ram",
#         "3": "cpu",
#         "4": "price"
#     }
#     f_type=input(f"{field}")
#     new_field=input("yangi qiymat kiriting>> ")
#     if f_type in field:
#         data=all_data()
#         data=[id][field[f_type]]=new_field
#         add_(data)
#
#
# def manager():
#     while True:
#         print("""1. hamma mahsulotni korish\n
#         2. Phone qoshish
#         3. TV qoshish
#         4. PC qoshish
#         5. Phone update
#         6. TV update
#         7. PC update
#         8. Phone delete
#         9. TV delete
#         10. PC delete
#         11. Phone korish
#         12. TV korish
#         13. PC korish\n""")
#
#         id=input("menudan birini tanlang:\n")
#         if id == "1":
#             view_phone()
#             view_tv()
#             view_pc()
#         elif id == "2":
#             add_phone()
#         elif id == "3":
#             add_tv()
#         elif id == "4":
#             add_pc()
#         elif id == "5":
#             update_phone()
#         elif id == "6":
#             update_tv()
#         elif id == "7":
#             update_pc()
#         elif id == "8":
#             delete_phone()
#         elif id == "9":
#             delete_tv()
#         elif id == "10":
#             delete_pc()
#         elif id == "11":
#             view_phone()
#         elif id == "12":
#             view_tv()
#         elif id == "13":
#             view_pc()
#
# manager()

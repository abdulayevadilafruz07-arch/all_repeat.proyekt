'''Assalomu alaykum'''
# students={
#     "1234566778":{
#         "name":"ali",
#         "phone": "123456778",
#         "age":12,
#         # 'email':
#     },
#     "234567890":{
#         "name":"vali",
#         "phone": "234567890",
#         "age":10
#     }
# }
# print(students)


# tahrirlash
# def update_students_info(students_dict,new_name=None,new_phone=None,new_age=None):
#     updates={}
#     if new_name:
#         updates["name"]=new_name
#     if new_phone:
#         updates["phone"]=new_phone
#     if new_age:
#         updates["age"]=new_age
#         students_dict.update(updates)
#         print('student malumotlari yangilandi',students_dict)
# students={"name":"ali","phone":"123456778","age":12}
# update_students_info(students,new_name="",new_phone="0000000000",new_age='98888')
# print(students)

#
# def add_student(d:dict):
#     name=input("name:")
#     phone=input("phone:")
#     age=input("age:")
#     s={
#         phone:{
#             "name":name,
#             "phone":phone,
#             "age":age,
#         }
#     }
#     d.update(s)
#     print(d)
# # add_student(students)
# print(students)


#
# def view_student(d:dict):
#     for k,v in d.items():
#         print(f"id.{k}. name:{v['name']} phone:{v['phone']}")
# # view_student(students)
# # print(students)

#
# def student_manager(d:dict):
#     while True:
#         kod=input("1. view student \n 2. add student \n 3. update student \n 4.break" )
#         if kod == "1":
#             view_student(d)
#         elif kod == "2":
#             add_student(d)
#         else:break
# student_manager(students)



# import re
# s=r'^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}'
# for i in range(3):
#     phone=input('phone')
#     if re.match(s,phone):
#         print('togri')
#         break
#     else:
#         print('xato, qaytadan kiriting')
# else:
#     print('3 marta xato kiritdingiz dastur toxtadi')







#
# import re
# student={}
# for i in range(3):
#     name=input("name")
#     if re.match(r"^[a-z0-9_-]{3,15}$",name):
#         student[name]=name
#         break
#     else:
#         print("faqat harf bolishi kerak")
# else:
#     student['name']=None
# for i in range(3):
#     phone=input("phone")
#     if re.match(r'^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$',phone):
#         student[phone]=phone
#         break
#     else:
#         print("qaytadan kiriting")
# else:
#     student['phone']=None
# for i in range(3):
#     email=input("email")
#     if re.match(r'[^@\t\r\n]+@[^@\t\r\n]+\.[^@\t\r\n]+',email):
#         student[email]=email
#         break
#     else:
#         print("qaytadan kiriting")
# else:
#     student['email']=None

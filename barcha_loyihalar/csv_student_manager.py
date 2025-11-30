import csv
def add_student():
    name = input("name")
    phone = input("phone")
    age = input("age")
    columns=['name','phone','age']
    with open('student2.csv','a',newline='',encoding='utf-8') as f:
        writer = csv.writer(f)
        # writer.writerow(columns)
        writer.writerows([name,phone,age])
add_student()

def read_student():
    s=0
    with open('student2.csv','r') as f:
        reader = csv.reader(f)
        count=0
        s=list(reader)
        for i in s:
            if count!=0:
                print(f'{count}. {i[0]} {i[1]} {i[2]}')
            else:
                print(f'{i[0]} {i[1]} {i[2]}')
            count+=1
        return s
read_student()
#
# def update_student():
#     with open('student2.csv','w') as f:
#         name=input("name")
#         phone=input("phone")
#         age=input("age")
#
#
def students_manager():
    while True:
        kod=input("")

names = ["Joy", "Betty", "Ella","Annete"]
grades = [75, 84, 65, 90]

for name,grade in  zip(names,grades):
    print(name,"scored",grade)

a = ('red','pink','yellow','blue')
b = enumerate(a)
print(list(b))

shopping_list = {"milk":250,"bread":150,"Eggs":200}
for shopping_list, price in shopping_list.items():
    print(f"{shopping_list}: {price}Ksh")

names = ["Emma", "Ken", "Zen", "Ashley"]
grades =[95, 85, 74, 98]
attendance = [77,69, 78, 89]

report = {}

for i_name, name in enumerate(names):
    grade, attendance in zip(grades,attendance)
 


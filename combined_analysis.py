def full_analysis(names,grades,attendance_dict):
    report = {}
    for i , name in enumerate(names):
        grade = grades[i]
        attend = attendance_dict.get(name,0)
        combined = (grade,attend)
        final_grade  = sum(combined)/2

        report[name] = final_grade
    return report
names = ("Karen","Greg","Tommy")
grades = (89,78,75)
attendance = {"Karen":88,"Greg":75,"Tommy":70}
print(full_analysis(names, grades, attendance))

d = {'apple':1,'banana':2,'orange':3,'grape':2}
v = 2
for k in d:
    if d[k] == v:
        print[k]
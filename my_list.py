#Defining the original list
mylist = ["Lisa","Joel","Kelly","Joy","Aaron","Maureen","John","Lucky","Noella","Ibrahim"]
#Splitting the original list and a asigning sublist 1 and sublist 2 
mid = len(mylist)//2
sublist1 = mylist[:mid]
sublist2 = mylist[mid:]
#Printing sublists 1 & 2 to STDOUT
print("======================Step 1 Output==================")
print("Original Sublist 1:",sublist1)
print("")
print("original sublist 2:",sublist2)
print("")
#Step 2: adding new employee 'Kriti Brown' to sublist 2
sublist2.append("Kriti Brown")
print("======================Step 2 Output==================")
print("added employee name sublist 2:",sublist2)
print("")
#Step 3: removing the second employee from sublist 1
print("======================Step 3 Output==================")
sublist1.pop(2)
print("substracted second employee name sublist 1:",sublist1)
print("")
#Step 4: sumberging sublist 1 and sublist2
print("======================Step 4 Output==================")
list = sublist1 + sublist2
print("merged list:",list)
print("")
#defining salary list
print("======================Step 5 Output==================")
salarylist = [15000,30000,55000,25000,40000,70000,65000,90000,75000,60000]
#apply 4% increase to each sallary
salarylist = [salary * 1.04 for salary in salarylist]
print("raised salary by 4%:",salarylist)
print("")
#sorting the salary list to show the top three salaries
print("======================Step 6 Output==================")
salarylist.sort(reverse=True)
top3 = salarylist[:3]
print("Top 3 Salaries:",top3)

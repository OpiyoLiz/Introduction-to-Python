#global variable (defined outside the function)
value=10
def show_values():
    #local variables with the same name as globaL variable
    value = 75
    print("Inside the function,value=",value)

# Call the function
show_values()

#print the variable outside the function 
print ("Outside the function,value=",value)
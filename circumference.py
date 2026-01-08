#Defining a function to calculate and print the circumference of a circle
#Explanation:

#The circumference of a circle is culculated using formular 2*pi*r
#Where r is the radius of the circle and pi is approximately 3.14159

def print_circum(radius):
    pi = 3.14159
    circumference = 2 * pi * radius
    print(f"The circumference of a circle with radius {radius} is {circumference}")

#Defining radius variables
radius1 = 7
radius2 = 15
radius3 = 4.5

#Calling the function three times with different radius values

print_circum (radius1)
print_circum (radius2)
print_circum (radius3)


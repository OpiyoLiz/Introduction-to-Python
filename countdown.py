#The given countdown function
def countdown (n):
    if n <= 0:
        print("Blastoff!")
    else:
        print (n)
        countdown(n - 1)

    #Recursive function countup

def countup (n):
        if n >= 0:
            print("Blastoff!")
        else:
            print (n)
            countup(n + 1 )

#python program

num = int(input("Enter a number:"))
print("You entered:",num)
if num >0:
    countdown(num)
elif num < 0:
    countup(num)
else:
    countdown(num)









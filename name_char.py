#display name and print characters n from the left
name = input("Enter your name:")
n = int(input("Enter the number of characters(n):"))

print("First", n,"characters from the left:")
print(name[:n])

#count number of vowels
vowels = "aeiouAEIOU"
count = 0
for char in name:
    if char in vowels:
        count += 1

print("Number of vowels:",count)

#Reverse the name
name = "Elizabeth"
reversed_name = name[::-1]

print(reversed_name)




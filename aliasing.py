letters = ['a','b','c']
alias_letters = letters

print(letters is alias_letters)
alias_letters.append('d')
print(letters)
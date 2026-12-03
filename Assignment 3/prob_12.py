string = input("Enter a string: ")
char = input("Enter a character to find: ")

first = string.find(char)
last = string.rfind(char)

print("First occurrence:", first)
print("Last occurrence:", last)

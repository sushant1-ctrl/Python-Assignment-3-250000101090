string = input("Enter a string: ")
char = input("Enter a character: ")

starts = string.startswith(char)
ends = string.endswith(char)

print("Starts with", char, ":", starts)
print("Ends with", char, ":", ends)

numbers = [12, 7, 23, 8, 15, 34, 19, 10]
even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("List:", numbers)
print("Even numbers:", even_count)
print("Odd numbers:", odd_count)

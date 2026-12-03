list1 = [10, 20, 30]

list2 = list1.copy()
list3 = list1

list1[0] = 100

print("list1:", list1)
print("list2 (copied):", list2)
print("list3 (assigned):", list3)

my_tuple = (10, 20, 30)

print("Original tuple:", my_tuple)

temp_list = list(my_tuple)
temp_list.append(40)
modified_tuple = tuple(temp_list)

print("Modified tuple:", modified_tuple)

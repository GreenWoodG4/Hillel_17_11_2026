my_list = [1, 2, 3, 4, 5, -32, 7, 8, -9, 10, 0]

new_list = []
for i in my_list:
    new_list.append(i**2)

print(new_list)

new_list2 =[i**2 for i in my_list]
print(new_list2)

new_list3 =[i**2 for i in my_list if i > 0]
print(new_list3)

new_list4 =['Hello' for i in my_list if i > 0]
print(new_list4)

n = 5
new_list5 =[None for _ in range(n)]
print(new_list5)

for _ in range(n):
    print("Hello")

numbers = {x: x * 2 for x in range(5)}
print(numbers)


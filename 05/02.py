import random

number = random.randint(1,100)
print(f'Random Number: {number}')
print(random.random())

my_list = ['Red', 'Green', 'Yellow', 'Blue']
print(random.choice(my_list))
print(random.choices(my_list, k=3))
print(random.shuffle(my_list))
print(my_list)
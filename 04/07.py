#
# template = 'My name is %s and I am %d years old'
# name = 'Bob'
# age = 25
# print(template)
# print(template % (name,age))
#
# template = 'My name is {} and I am {} years old'
# name = 'Bob'
# age = 25
# print(template)
# print(template.format(name,age))
# template = 'My name is {0} and I am {1} years old'
# print(template.format(name,age))
# template = 'My name is {name} and I am {age} years old'
# print(template.format(name=name,age=age))
name = 'Bob'
age = 25

name_2 = 'Junior'
age_2 = 25
print(f'My name is {name:^10} I am {age +2:^10} years old')
print(f'My name is {name_2:>10} I am {age_2 +2:>10} years old')
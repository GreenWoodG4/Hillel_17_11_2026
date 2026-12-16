from os import name


def func(name):
    print(f'Hello,{name}')

l_f = lambda name, age: print(f'Hello World{name} {age}')

func('alice', 23)
l_f('bob', 25)
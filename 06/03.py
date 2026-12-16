

name = 'Bob'
# 2 otstupa

def func_1():
    name = 'Alice'
    print(name)
    return name

def func_2(name):
    print(name)


def func_3():
    def inner_func():
        nonlocal name
        name = 'Eve'
        print(name)

    name = 'Charlie'
    inner_func()
    print('func_3:', name)

name = func_1()
func_2('David')
func_3()
print('Global name:', name)


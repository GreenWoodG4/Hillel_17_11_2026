def decorator(func):
    def wrapper():
        print("------start------")
        func()
        print("------End-------")
    return wrapper


@decorator # func = decorator(func)
def func():
    print("I'm alone function")


...
func()
...


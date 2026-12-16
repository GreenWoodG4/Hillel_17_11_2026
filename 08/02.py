def bread(bul):
    def wrapper():
        print(r"/-------\\")
        bul()
        print(r"\_______/")
    return wrapper


def vegetables(func):
    def wrapper():
        print("-tomato-")
        func()
        print('-cucumber-')
    return wrapper

@bread
@vegetables
def sandwich():
    print("Sandwich")



sandwich()
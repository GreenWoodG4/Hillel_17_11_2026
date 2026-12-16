
def func(a = "shout"):
    def wishper(text = 'Hi'):
        return text.lower() + '...'

    def shout(test = 'hi'):
        return text.upper() + '!!!'

    if a == 'shout':
        return shout
    else:
        return wishper()

result = func()
print(result)
print(result())
print(func('shout')('Serhii'))
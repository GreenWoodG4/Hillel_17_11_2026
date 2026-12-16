def func(a, c, d,  *args):
    print(f'a: {a}')
    print(f'b: {c}')
    print(f'args: {args}')
    print('*'*10)

a = 10
b = 20
c = 30
d = 40
func(d, a, c, 100)
func(1, 2, 4)
func(2, 4)
func(a=a,d=d, c=c, b=100)
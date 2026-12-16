from copy import deepcopy


a = [5, 45,[1,2,3], 6]

b = deepcopy(a)

b =  a.copy()
c = a[:]
d = copy(a)
e = list(a)

d.append('Hello')
a.pop()
c.insert(0, 'World')
print(a)
print(b)
print(c)
print(d)


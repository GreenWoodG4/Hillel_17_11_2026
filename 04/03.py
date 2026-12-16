from copy import copy


a = [5, 45, 6]



b =  a.copy()
c = a[:]
d = copy(a)
e = list(a)

d.append('Hello')
a.pop()
c.insert(0, 'Wordl')
print(a)
print(b)
print(c)
print(d)

# a = 1345
# b = 1345
# print(id(a))
# print(id(b))
#
# m = 'Hello World'
# n = 'Hello World'
# print(id(m))
# print(id(n))
#
# c = 1
# r = True
# print(id(c))
# print(id(r))
from operator import index
from sys import set_int_max_str_digits


# def second_index(text, some_str):
#     firs = text.index(some_str)
#     text_2 = text[firs:]
#     second = text_2.index(some_str)
#     return second
#
# print(second_index('sims', 's'))



text = ('sims')
index_1 = 's'

num_1 = text.index(index_1)
print(num_1)

text_2 = text[num_1+1:]
print(text_2)

num_2 = text_2.index(index_1) + num_1 + 1

print(num_2)

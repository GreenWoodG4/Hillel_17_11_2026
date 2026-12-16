from operator import truediv
from time import process_time_ns

# from random import random

# num = int(input("Enter your number: "))
# square_of_num = num * num
# print(square_of_num)

# num1 = int(input("Enter num1: "))
# num2 = int(input("Enter num2: "))
# num3 = int(input("Enter num3: "))
# average = (num1 + num2 + num3) / 3
# print("Average:",round(average, 2))

# count = int(input("Minutes_count: "))
# hours_count = count // 60
# minutes_count = count % 60
# print(hours_count,"hours", minutes_count,"minutes")

# price = float(input("Enter the price: "))
# discount = float(input("Enter the discount (%): "))
# total = price - (price * discount / 100)
# print("Price with discount:",round(total, 2))

# num = int(input("Enter the integer number: "))
#
# last = num % 10
#
# print("Last number:",last)

# num = int(input("Enter a four-digit num: "))
# num1,num2 = divmod(num,1000)
# num2,num3 = divmod(num2,100)
# num3,num4 = divmod(num3,10)
# num4,num0 = divmod(num4,1)
# print(num1)
# print(num2)
# print(num3)
# print(num4)
#
# num = int(input("Enter a four-digit num: "))
# num1 = num // 1000
# num2 = num // 100 % 10
# num3 = num // 10 % 10
# num4 = num % 10
# print(num1)
# print(num2)
# print(num3)
# print(num4)

# flake8 01/06.py
# pip install flake8

# num1 = float(input('Enter the number one: '))
# operation = input('Choose operator (+ , - , *, /): ')
# num2 = float(input('Enter the number two: '))
#
# if operation == '/':
#     if num2 != 0:
#         result = num1 / num2
#     else:
#         result = 'Division by zero! Try again!'
# elif operation == '+':
#     result = num1 + num2
# elif operation == '-':
#     result = num1 - num2
# elif operation == '*':
#     result = num1 * num2
# else:
#     result = 'Try again, not correct operation!'
#
# print(result)

# year = int(input('Enter the year: '))
# if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
#     result = 'Year is leap'
# # if  year % 100 == 0 and year % 400 != 0:
# #     result = 'Year not leap'
# # elif year % 4 == 0:
# #     result = 'Year is leap'
# else:
#     result = 'Year not leap'
#
# print(result)

# light = input('Enter the color(red, yellow, green): ')
# if light == 'red':
#     result = 'Stop!'
# elif light == 'yellow':
#     result = 'Wait!'
# elif light == 'green':
#     result = 'You can go!'
# else:
#     result = 'Light is not correct'
# print(result)

# light = input('Enter the color(red, yellow, green): ')
#
# match light:
#     case 'red':
#         print('Stop!')
#     case 'yellow':
#         print('Wait')
#     case 'green':
#         print('You can go!')
#     case _:
#         print('Light is not correct')

# username = input('What is your name? ')
# mail = input('Mail: ')
# age = input('Your age? ')
# password = input('Password pls: ')
# is_valid = True
# if len(username) < 5:
#     print('Name must be at least 5 symbols!')
#     is_valid = False
# elif username[0].isdigit():
#     print("Name can't start with a number!")
#     is_valid = False
# elif ' ' in username:
#     print('Space in name! Try again!')
#     is_valid = False
#
# if mail.count('@') > 1:
#     print('Must be one symbol @. Try again!')
#     is_valid = False
# elif '@' not in mail:
#     print('Symbol @ not in mail! Try again!')
#     is_valid = False
# if not age.isdigit():
#     print('In age must be only number!')
#     is_valid = False
# elif int(age) < 16:
#     print('Too young!')
#     is_valid = False
#
# if len(password) < 8:
#     print('Password too short!')
#     is_valid = False
# elif ' ' in password:
#     print('Space in password!')
#     is_valid = False
# elif password.count(password[0]) == len(password):
#     print('Password must not be same symbol!')
#     is_valid = False
#
# if is_valid:
#     print('Data is valid!')
# else:
#     print('Data is not valid!')

# 11

# while True:
#     print('1 - Print greeting')
#     print('2 - Show numbers from 1 to 10')
#     print('3 - Calculate sum from 1 to N')
#     print('0 - Exit')
#     text = input("Choose command: ")
#     if text == '1':
#         print("Hello")
#     elif text == '2':
#         for i in range(1, 11):
#             print(i)
#     elif text == '3':
#         count = 1
#         sum_n = 0
#         n_num = input("Enter number: ")
#         if not n_num.isdigit():
#             print('Not correct data! Enter the number!')
#             continue
#         while count <= int(n_num):
#             sum_n += count
#             count += 1
#         print(sum_n)
#     elif text == '0':
#         print('Program finished successfully')
#         break
#     else:
#         print('Command not found!')

# 12
# count = 2
# is_prime = True
# num = input('Enter positive integer number: ')
# if not num.isdigit():
#     print('Enter a positive integer!')
# else:
#
#     num = int(num)
#     if num < count:
#         is_prime = False
#     while count < num:
#         if num % count == 0:
#             is_prime = False
#         count += 1
#     if is_prime:
#         print('Number:', num, 'is prime!')
#     else:
#         print('Number:', num, 'is not prime!')

# 13

# num = input('Enter the number!: ')
# count0 = 0
# count1 = 0
# count2 = 1
# result = ''
# if not num.isdigit() or int(num) == 0:
#     print('Enter a positive integer!')
# else:
#     while count0 < int(num):
#         next_num = count1 + count2
#         result += str(count1) + ', '
#         count1 = count2
#         count2 = next_num
#         count0 += 1
#     print('The first', num, 'Fibonacci numbers:', result[:-2])

# 14

# num = int(input('Enter the number: '))
# new = 0
# count = 0
# if num < 0:
#     print('Enter a non-negative number!')
# else:
#     if num == 0:
#         count = 1
#     while num > 0:
#         last_num = num % 10
#         num = num // 10
#         new += last_num
#         count += 1
#     print('Sum of digits: ', new)
#     print('Number of digits: ', count)

# 15

# h = 5
# w = 3
# for i in range(w):
#     print('*' * h)
#
# w = 5
# for i in range(w):
#     print('*' * (i+1))
#
# w = 5
# for i in range(w):
#     print('*' * (w - i))
#
# w = 5
# for i in range(w):
#     if 0 < i < w - 1:
#         print('*' + ' ' * (w-2) + '*')
#     else:
#         print('*' * w)

# 16

# a = [1, 23, 'ads']
# if len(a) > 1:
#     a.insert(0, a[-1])
#     a.pop()
# print(a)

# 17
# a = [1, 23, 42, 23, 422, 23, 32]
# print(len(a))
# b = (len(a)+1) // 2
# print(b)
# c = [a[:b],a[b:]]
# print(c)

# 18

# a = [9, 0, 7, 31, 0, 45, 0, 45, 0, 45, 0, 0, 96, 0]
# b = a.count(0)
# while 0 in a:
#     a.remove(0)
# a.extend([0] * b)
# print(a)

# 19

# a = [0, 1, 7, 2, 4, 8]
# b = a[::2]
# c = 0
# d = 0
# if len(a) > 0:
#     for i in b:
#         c = (c + i)
#     d = c * a[-1]
#     print(d)
# else:
#     print(d)

# 20

# import random
#
# a = random.randint(3,10)
# print('A:', a)
# num = []
# for i in range(a):
#     num.append(random.randint(1, 10)) num = [random.randint(1,10) for i in range(a)]
# print(num)
#
# result = [num[0], num[2], num[-2]]
# print(result)

# 21

# day1_users = ["alice", "bob", "charlie", "david", "alice", "eva"]
# day2_users = ["bob", "frank", "eva", "george", "charlie", "charlie"]
#
# set_1 = set(day1_users)
# set_2 = set(day2_users)
#
# print(set_1 | set_2)
# print(set_1 & set_2)
# print(set_1 - set_2)

# 22

# orders = [
#     ["хліб", "молоко"],
#     ["молоко", "хліб"],
#     ["сік", "хліб"],
#     ["хліб", "молоко"]
# ]
# new_order = set()
# for i in orders:
#     order = frozenset(i)  #a = {frozenset(i) for i in orders}
#     new_order.add(order)
# print(new_order)
# print(len(new_order))

# 23

# from collections import Counter
#
# text = "python python java python c++ java python c++ javascript"
#
# text = text.split()
# counts = Counter(text)
# top_2 = counts.most_common(2)
# print('Top 2 languages:')
# for lang, n in top_2:
#     print(f'{lang}: {n}')

# # 24
# import keyword
# import string
#
# usable = True
# name = input('Enter the variable name: ')
# if name == '':
#     usable = False
# else:
#     if name[0].isdigit():
#         usable = False
#     if name != name.lower():
#         usable = False
#     if name in keyword.kwlist:
#         usable = False
#     if ' ' in name:
#         usable = False
#     if name == '_' * len(name) and len(name) > 1:
#         usable = False
#     for char in name:
#         if char in string.punctuation and char != '_':
#             usable = False
#
# print(usable)
#




# 25
# import string
#
# text = input("Enter the text: ")
#
# hashtag = ''
# for char in text.title():
#     if char not in string.punctuation and char != ' ':
#         hashtag += char
# hashtag = hashtag[:140]
# print('#' + hashtag)

#26

# import string
#
# letters = input().split('-')
# letter_1 = letters[0]
# letter_2 = letters[1]
# start = string.ascii_letters.find(letter_1)
# end = string.ascii_letters.find(letter_2)
# print(string.ascii_letters[start:end+1])

# 27

# num = int(input('Enter the number: '))
#
# if 0 <= num < 8640000:
#     days, rest = divmod(num, 24 * (60 * 60))
#     hours, rest = divmod(rest, (60 * 60))
#     minutes, second = divmod(rest, 60)
#     s_h = str(hours).zfill(2)
#     s_m = str(minutes).zfill(2)
#     s_s = str(second).zfill(2)
#     if days % 100 in (11, 12, 13, 14):
#         word = 'dniv'
#     elif days % 10 in (2, 3, 4):
#         word = 'dni'
#     elif days % 10 == 1:
#         word = 'den'
#     else:
#         word = 'dniv'
#     print(f"{days} {word}, {s_h}:{s_m}:{s_s}")


# 28

# num = int(input('Enter the number: '))
# while num > 9:
#     new = 1
#     for i in str(num):
#         new *= int(i)
#     num = new
#
# print(num)

# 29

# def say_hi(name, age):
#     return (f"Hi. My name is {name} and I'm {age} years old")
#
# assert say_hi("Alex", 32) == "Hi. My name is Alex and I'm 32 years old", 'Test1'
# assert say_hi("Frank", 68) == "Hi. My name is Frank and I'm 68 years old", 'Test2'
# print('ОК')

# 30

# def correct_sentence(text):
#     text = text[0].upper() + text[1:]
#     if not text.endswith('.'):
#         text += '.'
#     return text
#
#
# assert correct_sentence("greetings, friends") == "Greetings, friends.", 'Test1'
# assert correct_sentence("hello") == "Hello.", 'Test2'
# assert correct_sentence("Greetings. Friends") == "Greetings. Friends.", 'Test3'
# assert correct_sentence("Greetings, friends.") == "Greetings, friends.", 'Test4'
# assert correct_sentence("greetings, friends.") == "Greetings, friends.", 'Test5'
# print('ОК')

# 31

# def second_index(text, some_str):
#     index_1 = text.find(some_str)
#     text_2 = text[index_1+1:]
#     index_2 = text_2.find(some_str)
#     if index_2 == -1:
#         return None
#     return index_2 + index_1 + 1
#
#
# assert second_index("sims", "s") == 3, 'Test1'
# assert second_index("find the river", "e") == 12, 'Test2'
# assert second_index("hi", "h") is None, 'Test3'
# assert second_index("Hello, hello", "lo") == 10, 'Test4'
# print('ОК')


# word = 'a.'
# word = word.lower().replace('.','')
#
#
#
# is_palindrome = word == word[::-1]
#
# print(is_palindrome)
import string

text = 'aurora'
new_text = ''
for i in text:
    if i not in string.punctuation:
        new_text += i

print(new_text)

new_text = new_text.lower().replace(' ', '')
print(new_text)

new_text = new_text == new_text[::-1]
print(new_text)








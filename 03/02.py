

a = 5

result = 0
n = 0
while n <= a:
    # n += 1
    if n == 50:
        n += 1
        continue
    if n % 2 == 0:
        result += n
        if result > 1000:
            break
    n += 1
    print(result)
else:
    print("Hello")
print(result)
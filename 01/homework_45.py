num = int(input('Enter the number: '))
width = len(str(num * num))
for i in range(1,num + 1):
    for j in range(1,num + 1):
        print(f'{i * j:{width}}', end=" ")
    print()
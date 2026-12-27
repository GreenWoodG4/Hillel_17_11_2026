text = input('Enter the text: ')
char = []
for i in text:
    if text.count(i) > 1 and f"'{i}'" not in char and i != ' ':
        char.append(f"'{i}'")
if char:
    print('Char', " and ".join(char), 'repeat.')
else:
    print('All char in text is uniq')
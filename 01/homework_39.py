def first_word(text):
    words = ""
    for i in text:
        if i.isalnum() or i == "'":
            words += i
        else:
            words += " "
    words = words.split()
    if words:
        return words[0]
    else:
        return ""


assert first_word("Hello world") == "Hello", 'Test1'
assert first_word("greetings, friends") == "greetings", 'Test2'
assert first_word("don't touch it") == "don't", 'Test3'
assert first_word(".., and so on ...") == "and", 'Test4'
assert first_word("hi") == "hi", 'Test5'
assert first_word("Hello.World") == "Hello", 'Test6'
assert first_word("") == "", 'Test7'
print('OK')

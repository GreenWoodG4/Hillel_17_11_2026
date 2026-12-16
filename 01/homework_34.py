import string

def is_palindrome(text):

    new_text = ''
    for i in text:
        if i not in string.punctuation:
            new_text += i
    new_text = new_text.lower().replace(' ', '')
    new_text = new_text == new_text[::-1]
    return new_text

assert is_palindrome('A man, a plan, a canal: Panama') == True, 'Test1'
assert is_palindrome('0P') == False, 'Test2'
assert is_palindrome('a.') == True, 'Test3'
assert is_palindrome('aurora') == False, 'Test4'
print("ОК")
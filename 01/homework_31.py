def second_index(text, some_str):
    index_1 = text.find(some_str)
    text_2 = text[index_1+1:]
    index_2 = text_2.find(some_str)
    if index_2 == -1:
        return None
    return index_2 + index_1 + 1


assert second_index("sims", "s") == 3, 'Test1'
assert second_index("find the river", "e") == 12, 'Test2'
assert second_index("hi", "h") is None, 'Test3'
assert second_index("Hello, hello", "lo") == 10, 'Test4'
print('ОК')
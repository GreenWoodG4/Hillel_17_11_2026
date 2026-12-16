def popular_words (text, words):
    count = []
    text_world = text.lower().split()
    for i in words:
        count.append(text_world.count(i))
    return dict(zip(words,count))

assert popular_words('''When I was One I had just begun When I was Two I was nearly new ''', ['i', 'was', 'three', 'near']) == { 'i': 4, 'was': 3, 'three': 0, 'near': 0 }, 'Test1'
print('OK')

def add_one(some_list):

    num = "".join([str(i) for i in some_list])
    num_2 = int(num) + 1
    num_3 = [int(i) for i in str(num_2)]
    return num_3



assert add_one([1, 2, 3, 4]) == [1, 2, 3, 5], 'Test1'
assert add_one([9, 9, 9]) == [1, 0, 0, 0], 'Test2'
assert add_one([0]) == [1], 'Test3'
assert add_one([9]) == [1, 0], 'Test4'
print("ОК")
def common_elements():
    result_3 = set(i for i in range(100) if i % 3 == 0)
    result_5 = set(i for i in range(100) if i % 5 == 0)
    return result_3 & result_5

assert common_elements() == {0, 75, 45, 15, 90, 60, 30}

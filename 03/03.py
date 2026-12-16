while True:
    age = input("Enter age: ")
    if age.isdigit() and 0 < int(age) <= 100:
        break
    print("invalid age!")

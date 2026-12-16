age = input("Age: ")
if not age.isdigit() or int(age) <= 0:
    print("Invalid Age!")
elif int(age) <= 5:
    print("Milk")
elif int(age) < 18:
    print("Orange Jucie")
elif int(age) < 60:
    print("Beer")
elif int(age) < 120:
    print("Tea")
else:
    print("Invalid age.")

try:
    n = int(input("Enter the number (1-9): "))
except ValueError:
    print("Not a number")
else:
    print("  _~_   "*n)
    print(" (o o)  "*n)
    print(" / V \\  "*n)
    print("/( _ )\\ "*n)
    print(" ^^ ^^  "*n)
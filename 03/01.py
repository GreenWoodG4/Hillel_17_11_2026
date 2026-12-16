a = "as    das   dsad       @sa  das"
data = a.split()
print(data)
new_b = " ".join(data)
print(new_b)

print(new_b.find("d", 15, 19))

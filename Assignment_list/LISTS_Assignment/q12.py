a = [1, 2, 3, 4, 5, 6]
index = int(input("Enter index: "))
new_list = []
i = index
while i < len(a):
    new_list.append(a[i])
    i = i + 1
print(new_list)

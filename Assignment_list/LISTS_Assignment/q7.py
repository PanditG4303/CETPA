l = [1, 1, 2, 3, 4, 4, 5, 1]
pos = 2
element = 12
new_list = []
i = 0
while i < len(l):
    if i == pos:
        new_list.append(element)
    new_list.append(l[i])
    i = i + 1
print(new_list)

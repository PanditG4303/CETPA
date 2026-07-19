l = [1, 1, 2, 3, 4, 4, 5, 1]
new_list = []
i = 0
while i < len(l):
    found = 0
    j = 0
    while j < len(new_list):
        if new_list[j] == l[i]:
            found = 1
        j = j + 1
    if found == 0:
        new_list.append(l[i])
    i = i + 1
print(new_list)

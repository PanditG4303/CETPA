l = [1, 1, 2, 3, 4, 4, 5, 1]
unique_list = []
i = 0
while i < len(l):
    count = 0
    j = 0
    while j < len(l):
        if l[j] == l[i]:
            count = count + 1
        j = j + 1
    if count == 1:
        unique_list.append(l[i])
    i = i + 1
print(unique_list)

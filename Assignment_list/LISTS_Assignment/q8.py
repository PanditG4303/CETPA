l = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']
new_list = []
i = len(l) - 1
while i >= 0:
    s = l[i]
    rev = ""
    j = len(s) - 1
    while j >= 0:
        rev = rev + s[j]
        j = j - 1
    new_list.append(rev)
    i = i - 1
print(new_list)

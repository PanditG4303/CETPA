original = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']
new_list = []
i = 0
while i < len(original):
    if i != 0 and i != 4 and i != 5:
        new_list.append(original[i])
    i = i + 1
print(new_list)

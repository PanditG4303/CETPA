s = input("Enter a string: ")
unique_list = []
i = 0
while i < len(s):
    c = s[i]
    count = 0
    j = 0
    while j < len(s):
        if s[j] == c:
            count = count + 1
        j = j + 1
    if count == 1:
        unique_list.append(c)
    i = i + 1
print(unique_list)

l = [45, 12, 78, 3, 56, 9]
smallest = l[0]
i = 1
while i < len(l):
    if l[i] < smallest:
        smallest = l[i]
    i = i + 1
print(smallest)

# Q.14 Write a Python program to remove the characters which have odd index values of a given string.
s = input("Enter string: ")
r = ""
i = 0
for ch in s:
    if i % 2 == 0:
        r += ch
    i += 1
print("Odd index hatane ke baad:", r)

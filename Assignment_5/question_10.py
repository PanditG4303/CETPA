# Q.10 Write a Python program to get a string made of the first 2 and the last 2 chars from a given a string. If the string length is less than 2, return instead of the empty string.
s = input("Enter string: ")
c = 0
for ch in s:
    c += 1
if c < 2:
    print("Empty String")
else:
    r = s[0:2] + s[c - 2:c]
    print("Result:", r)

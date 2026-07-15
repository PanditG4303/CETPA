# Q.13 Write a Python program to add 'ing' at the end of a given string (length should be at least 3). If the given string already ends with 'ing' then add 'ly' instead. If the string length of the given string is less than 3, leave it unchanged.
s = input("Enter string: ")
c = 0
for ch in s:
    c += 1
if c < 3:
    print("Result:", s)
else:
    if s[c - 3:c] == "ing":
        print("Result:", s + "ly")
    else:
        print("Result:", s + "ing")

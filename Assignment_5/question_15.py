# Q.15 Write a Python program to convert a given string to all uppercase if it contains at least 2 uppercase characters in the first 4 characters.
s = input("Enter string: ")
u = 0
i = 0
for ch in s:
    if i < 4:
        if ch >= "A" and ch <= "Z":
            u += 1
    i += 1
r = ""
if u >= 2:
    for ch in s:
        if ch >= "a" and ch <= "z":
            r += ch.upper()
        else:
            r += ch
    print("Uppercase wala shabd:", r)
else:
    print("Normal shabd:", s)

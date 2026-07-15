# Q.4 Write a program that accepts the string and replace all spaces by "#" symbol.
s = input("Ek shabd likho jisme space ho: ")
r = ""
for ch in s:
    if ch == " ":
        r += "#"
    else:
        r += ch
print("Naya shabd:", r)

# Q.1 Write a program to accept a string and display the string with changed case(Change upper and lower case)
s = input("Ek shabd likho: ")
r = ""
u = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
l = "abcdefghijklmnopqrstuvwxyz"
for c in s:
    f = 0
    for i in range(26):
        if c == u[i]:
            r += l[i]
            f = 1
            break
    if f == 0:
        for i in range(26):
            if c == l[i]:
                r += u[i]
                f = 1
                break
    if f == 0:
        r += c
print("Case badalne ke baad:", r)

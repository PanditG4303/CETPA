# Q.9 Write a program that takes full name as input and displays the abbrevations of the first and middle names except the last name which is displayed as it is.
s = input("Pura naam likho: ")
p = s.split()
r = ""
i = 0
for w in p:
    i += 1
j = 0
for w in p:
    j += 1
    if j == i:
        r += w
    else:
        r += w[0] + "."
print("Chota naam:", r)

# Q.6 Write a program which accepts a strings and count the frequency of each vowel.
s = input("Enter string: ")
v = ["a", "e", "i", "o", "u"]
c = [0, 0, 0, 0, 0]
for ch in s:
    for i in range(5):
        if ch == v[i] or ch == v[i].upper():
            c[i] += 1
            break
print("A ki ginti:", c[0])
print("E ki ginti:", c[1])
print("I ki ginti:", c[2])
print("O ki ginti:", c[3])
print("U ki ginti:", c[4])

# Q.8 WAP to remove vowels from the string.
s = input("Ek shabd likho: ")
r = ""
v = ["a", "e", "i", "o", "u"]
for ch in s:
    add = 1
    for x in v:
        if ch == x or ch == x.upper():
            add = 0
            break
    if add == 1:
        r += ch
print("Bina vowel ka shabd:", r)

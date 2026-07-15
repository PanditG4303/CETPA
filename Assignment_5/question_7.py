# Q.8 WAP to remove vowels from the string.
s = input("Ek shabd likho: ")
r = ""
v = "aeiouAEIOU"
for ch in s:
    m = 0
    for x in v:
        if ch == x:
            m = 1
            break
    if m == 0:
        r += ch
print("Bina vowel ka shabd:", r)

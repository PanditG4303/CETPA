# Q.5 Write a program that delete the character at specific position.
s = input("Ek shabd likho: ")
p = int(input("Kaunsi position ka akshar hatana hai (0 se shuru): "))
r = ""
i = 0
for ch in s:
    if i != p:
        r += ch
    i += 1
print("Hatane ke baad naya shabd:", r)

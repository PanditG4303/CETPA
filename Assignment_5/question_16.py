# Q.16 Write a Python program to print the index of the character in a string.
s = input("Enter string: ")
i = 0
for ch in s:
    print("Current character", ch, "position at", i)
    i += 1

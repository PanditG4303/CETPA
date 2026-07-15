# Q.12 Write a Python program to get a single string from two given strings, separated by a space and swap the first two characters of each string.
a = input("Pehla shabd likho: ")
b = input("Dusra shabd likho: ")
x = b[0:2] + a[2:]
y = a[0:2] + b[2:]
print("Mila ke result:", x + " " + y)

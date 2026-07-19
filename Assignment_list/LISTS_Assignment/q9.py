l = ['level', 'hello', '1221', '789', 'wow']
palindromes = []
i = 0
while i < len(l):
    s = l[i]
    rev = ""
    j = len(s) - 1
    while j >= 0:
        rev = rev + s[j]
        j = j - 1
    if s == rev:
        palindromes.append(s)
    i = i + 1
print(palindromes)

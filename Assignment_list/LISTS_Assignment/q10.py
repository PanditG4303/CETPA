start = int(input("Enter start number: "))
end = int(input("Enter end number: "))
squares = []
i = start
while i <= end:
    squares.append(i * i)
    i = i + 1
print(squares)

row = int(input("Enter how many rows you want for the mirrored triangle: "))

for i in range(1, row + 1):
    print(" " * (row - i), end="")
    print("*" * i)

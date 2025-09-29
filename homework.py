rows = int(input("Enter how many rows you want for the mirrored triangle: "))

for i in range(1, rows + 1):
    print(" " * (rows - i), end="")
    print("*" * i)

n = int(input("enter the num of rows"))
print("this is the half pyramid pattern")
for i in range(n):
    for j in range(i+1):
        print("❤️ ", end = "")
    print()
rs = int(input("enter the number of rows: "))

space = rs-1
for i in range(1, rs+1):
    for j in range(1, space+1):
        print(end = " ")
    space = space-1
    for j in range(2*i-1):
        print(end = "❤️")
    print()

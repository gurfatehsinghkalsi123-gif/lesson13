n = int(input("enter the rows you want: "))
print("this is my floyd's triangle")
temp = 1
for i in range(n):
    for j in range(i+1):
        print(temp, end=" ")
        temp = temp+1
    print()
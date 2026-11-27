n = int(input("Enter the number of rows: "))
num = 0 
for i in range(n):
    for j in range( i):
        print(chr(65 + num), end=" ")
        num += 1
    print()
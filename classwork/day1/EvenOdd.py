size = int(input("Enter: "))
countEnve = 0
countOdd = 0
arr = []

for i in range(size):
    ina = int(input("Arr: "))
    arr.append(ina)

for i in arr:
    if i % 2 == 0:
        countEnve +=1
    else:    
        countOdd +=1

print(countOdd)
print(countEnve)

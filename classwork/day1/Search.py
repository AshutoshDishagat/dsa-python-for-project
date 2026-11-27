size = int(input("Enter: "))

arr = []

for i in range(size):
    ina = int(input("Arr: "))
    arr.append(ina)

Target = int(input("Target: "))
count =0
for i in arr:
    if i == Target:

        print("Present")
        
        break
    else:
        print("NOt")    
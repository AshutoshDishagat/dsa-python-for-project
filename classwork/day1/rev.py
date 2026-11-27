size = int(input("Enter: "))

arr = []

for i in range(size):
    ina = int(input("Arr: "))
    arr.append(ina)

print(arr[::-1])    
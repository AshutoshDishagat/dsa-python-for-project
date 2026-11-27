size = int(input("Enter number of elements: "))

arr = []
print(f"Enter {size} integers:")
for _ in range(size):
    arr.append(int(input()))

index = 0
for i in range(size):
    if arr[i] != 0:
        arr[index], arr[i] = arr[i], arr[index]
        index += 1

print(arr)            
size = int(input("Enter number of elements: "))

arr = []
print(f"Enter {size} integers:")
for _ in range(size):
    arr.append(int(input()))

arr2 = []


for item in arr:
    if item not in arr2:
        arr2.append(item)

print("Original:", arr)
print("Array dupl:", arr2)
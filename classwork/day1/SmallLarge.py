size = int(input("Enter: "))
arr = []

for i in range(size):
    ina = int(input("Arr: "))
    arr.append(ina)


largest = arr[0]
smallest = arr[0]

for num in arr:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num


secLar = smallest
secSmall = largest


for num in arr:
    if num > secLar and num != largest:
        secLar = num
    if num < secSmall and num != smallest:
        secSmall = num


if secLar == smallest and largest == smallest:
    secLar = largest
if secSmall == largest and smallest == largest:
    secSmall = smallest


print("Largest:", largest)
print("Second Largest:", secLar)
print("Smallest:", smallest)
print("Second Smallest:", secSmall)

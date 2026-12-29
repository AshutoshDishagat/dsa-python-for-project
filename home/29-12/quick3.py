def quick(arr, low =0, high= None):
    if high is None:
        high = len(arr) -1

    if low < high:
        pvi_idx = pre(arr, low, high)
        quick(arr, low, pvi_idx-1)
        quick(arr, pvi_idx+1, high)    

count = 0
def pre(arr, low, high):
    global count 
    count +=1

    pvoit = arr[high]
    i = low -1

    for j in range(low, high):
        if arr[j]<= pvoit:
            i+=1
            arr[j], arr[i] = arr[i], arr[j]

    arr[i+1], arr[high] = arr[high], arr[i+1]

    return i+1

num = [3,36,2,8,1,4]
quick(num)
print(count)
print(num)                 
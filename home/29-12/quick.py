a =0
def quick(arr, low=0, high=None):
    
    if high is None:
        high = len(arr)-1

    if low < high:

        pvi_idx = pre(arr, low, high)
        quick(arr, low, pvi_idx-1)
        quick(arr,pvi_idx+1, high)

def pre(arr,low, high):
    global a
    pvoit = arr[high]
    i = low -1

    for j in range(low,high):
        if arr[j] <= pvoit:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            a += 1

    arr[i+1], arr[high] = arr[high], arr[i+1]
    a+=1
    new_idx = i+1
    if low==0 and high ==len(arr) -1:
        print("First: ", pvoit)
        print("Index", new_idx)

    return new_idx


num = [3,36,2,8,1,4]
quick(num)
print(a)
print(num)
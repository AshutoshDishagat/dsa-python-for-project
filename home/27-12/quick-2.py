def quick(arr, low = 0, high = None):
    if high is None:
        high = len(arr) -1

    if low < high:
        pvi_idx = parti(arr, low,high)
        quick(arr,low,pvi_idx-1)
        quick(arr,pvi_idx+1, high)

def parti(arr, low, high):
    piv = arr[high]
    i = low -1

    for j in range(low,high):
        if arr[j] <= piv:
            i +=1
            arr[i] , arr[j] = arr[j] , arr[i]

    arr[i+1] , arr[high] = arr[high], arr[i+1]
    return i+1
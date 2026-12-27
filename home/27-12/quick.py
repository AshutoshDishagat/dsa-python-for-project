def qquick(arr,low=0, high=None):
    if high is None:
        high = len(arr) -1

    if low < high:
        piv_index = partitaion(arr,low,high)
        qquick(arr, low,piv_index-1)
        qquick(arr,piv_index +1, high)

def partitaion(arr,low,high):
    pivot = arr[high]
    i = low -1

    for j in range(low,high):
          if arr[j] <= pivot:
              i += 1
              arr[i] , arr[j] = arr[j] , arr[i]

    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i +1

num = [10,7,3,2,9,4]

print(num)

qquick(num)

print(num)                
       
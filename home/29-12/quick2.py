def quick(arr, low =0, high=None):
    if high is None:
        high = len(arr)-1

    if low < high:
        pvi_idx = pre(arr, low, high)
        quick(arr , low , pvi_idx-1)
        quick(arr, pvi_idx +1, high )

count = 0

def pre(arr, low, high):
    global count
    count +=1
    pvoit = arr[low]
    i = low

    for j in range(low+1, high+1):
        if arr[j] >= pvoit:
            i +=1
            arr[j] ,arr[i] = arr[i] , arr[j]
    
    arr[i] , arr[low] = arr[low] , arr[i]
    sec = i

    if count == 2:
        print("Second" , pvoit)
        print("Index", sec)

    return sec   

num = [3,36,2,8,1,4]
quick(num)
print(count)
print(num) 


# Second 4
# Index 2
# 4
# [36, 8, 4, 3, 2, 1]
# PS C:\Python>          
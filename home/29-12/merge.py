count =0
def merge_sort(arr):
    if len(arr) <= 1:
        return arr


    mid = len(arr) //2
    left = merge_sort(arr[mid:])
    right = merge_sort(arr[:mid])

    return pre(left, right)

def pre(left, right):
    list = []
    i=j=0
    global count
    count +=1
    while i < len(left) and j < len(right):

        if left[i] >= right[j]:
            list.append(left[i])
            i+=1
        else :
            list.append(right[j])
            j+=1

    list.extend(left[i:])
    list.extend(right[j:])
    return list 

num = [10,7,3,2,9,4]
sorted_numbers = merge_sort(num)
print(count)
print(sorted_numbers)            
def insertion_sort(arr):
    n = len(arr)
    for i in range(n-1):
        min_idx = i
        for j in range(i,n):
            if arr[j]<arr[min_idx]:
                min_idx = j
        arr[min_idx],arr[i] = arr[i],arr[min_idx]
    return arr

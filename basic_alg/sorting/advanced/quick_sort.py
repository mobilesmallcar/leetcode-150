def quick_sort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1

    if low < high:
        _pi = _partition(arr, low, high)
        quick_sort(arr, low, _pi - 1)
        quick_sort(arr, _pi + 1, high)
    return arr

def _partition(arr,low,high):
    pivot = arr[high]
    i = low
    for j in range(low,high):
        if arr[j] <= pivot:
            arr[i],arr[j] = arr[j],arr[i]
            i += 1
    arr[i],arr[high] = arr[high],arr[i]
    return i
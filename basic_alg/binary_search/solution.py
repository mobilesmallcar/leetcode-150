
#左闭右闭
# def binary_search(arr: list[int], target: int) -> int:
#     left, right = 0, len(arr)-1
#     while left <= right:
#         mid = left + (right-left) // 2
#         if arr[mid] == target:
#             return mid
#         elif arr[mid] > target:
#             right = mid - 1
#         else:
#             left = mid + 1
#     return -1

#左闭右开
def binary_search(arr: list[int], target: int) -> int:
    left, right = 0, len(arr)  # right is exclusive
    while left < right:        # 注意：是 <，不是 <=
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] > target:
            right = mid        # 注意：不是 mid - 1
        else:
            left = mid + 1
    return -1
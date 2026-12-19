# Algorithm: Merge Sort
# Reference: https://en.wikipedia.org/wiki/Merge_sort
# Time Complexity:
# Best: O(n log n)
# Average: O(n log n)
# Worst: O(n log n)
# Space Complexity: O(n)
#
# Approach:
# Divide the array into two halves recursively until single elements remain.
# Merge the sorted halves to produce the final sorted array.

def merge(arr, low, high, mid):
    left = arr[low:mid + 1]
    right = arr[mid + 1:high + 1]

    i = 0
    j = 0
    k = low

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
        k += 1

    while i < len(left):
        arr[k] = left[i]
        i += 1
        k += 1

    while j < len(right):
        arr[k] = right[j]
        j += 1
        k += 1


def mergeSort(arr, low, high):
    if low >= high:
        return

    mid = low + (high - low) // 2

    mergeSort(arr, low, mid)
    mergeSort(arr, mid + 1, high)

    merge(arr, low, high, mid)


arr = [9, 4, 5, 3, 6, 2, 6, 2, 1]

print("Before Sorting:", arr)
mergeSort(arr, 0, len(arr) - 1)
print("After Sorting:", arr)
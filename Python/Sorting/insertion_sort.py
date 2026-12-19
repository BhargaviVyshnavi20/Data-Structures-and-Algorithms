# Algorithm: Insertion Sort
# Reference: https://en.wikipedia.org/wiki/Insertion_sort
# Time Complexity:
# Best: O(n)
# Average: O(n^2)
# Worst: O(n^2)
# Space Complexity: O(1)
#
# Approach:
# Take each element and compare it with elements in the sorted portion.
# Shift larger elements to the right and insert the current element.

def insertionSort(arr):
    n = len(arr)

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


arr = [9, 4, 5, 3, 6, 2, 6, 2, 1, -1]

print("Before Sorting:", arr)
insertionSort(arr)
print("After Sorting:", arr)
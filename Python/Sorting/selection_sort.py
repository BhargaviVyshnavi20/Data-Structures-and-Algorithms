# Algorithm: Selection Sort
# Reference: https://en.wikipedia.org/wiki/Selection_sort
# Time Complexity:
# Best: O(n^2)
# Average: O(n^2)
# Worst: O(n^2)
# Space Complexity: O(1)
#
# Approach:
# Find the minimum element from the unsorted portion of the array.
# Swap it with the first element of the unsorted portion.

def selectionSort(arr):
    n = len(arr)

    for i in range(n - 1):
        min_idx = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[i], arr[min_idx] = arr[min_idx], arr[i]

    return arr


arr = [9, 4, 5, 3, 6, 2, 6, 2, 1]

print("Before Sorting:", arr)
selectionSort(arr)
print("After Sorting:", arr)
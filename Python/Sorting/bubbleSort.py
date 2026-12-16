# Algorithm: Bubble Sort
# Reference: https://en.wikipedia.org/wiki/Bubble_sort
# Time Complexity:
# Best: O(n)
# Average: O(n^2)
# Worst: O(n^2)
# Space Complexity: O(1)
#
# Approach:
# Compare adjacent elements and swap them if they are in the wrong order.
# Use a swapped flag to stop early when the array becomes sorted.

def bubbleSort(arr):
    n = len(arr)

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


arr = [9, 4, 5, 3, 6, 2, 6, 2, 1]

print("Before Sorting:", arr)
bubbleSort(arr)
print("After Sorting:", arr)
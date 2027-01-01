# Problem: Container With Most Water
# Problem Link: https://www.geeksforgeeks.org/problems/container-with-most-water0535/1
# Approach: Use two pointers starting from both ends of the array.
# Calculate the area and move the pointer with the smaller height.
# Time Complexity: O(n)
# Space Complexity: O(1)


class ContainerWithMostWater:

    def maxWater(self, arr: list[int]) -> int:
        left = 0
        right = len(arr) - 1

        best = 0

        while left < right:
            width = right - left
            curr = width * min(arr[left], arr[right])

            if curr > best:
                best = curr

            if arr[left] < arr[right]:
                left += 1
            else:
                right -= 1

        return best


if __name__ == "__main__":
    arr = [1, 8, 6, 2, 5, 4, 8, 3, 7]

    solution = ContainerWithMostWater()
    result = solution.maxWater(arr)

    print("Maximum Water:", result)
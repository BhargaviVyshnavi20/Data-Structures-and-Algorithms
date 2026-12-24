# Problem: Contains Duplicate
# Problem Link: https://leetcode.com/problems/contains-duplicate/
# Approach: Sort the array and check adjacent elements for duplicates.
# Time Complexity: O(n log n)
# Space Complexity: O(n) for Python sorted()

class ContainsDuplicate:
    def contains_duplicate(self, nums: list[int]) -> bool:
        arr = sorted(nums)

        for i in range(1, len(arr)):
            if arr[i] == arr[i - 1]:
                return True

        return False


if __name__ == "__main__":
    nums = [1, 2, 3, 1]

    solution = ContainsDuplicate()
    result = solution.contains_duplicate(nums)

    print("Contains Duplicate:", result)
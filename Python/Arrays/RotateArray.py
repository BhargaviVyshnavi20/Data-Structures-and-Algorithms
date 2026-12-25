# Problem: Rotate Array
# Problem Link: https://leetcode.com/problems/rotate-array/
# Approach: Use the reversal algorithm to rotate the array in-place.
# Time Complexity: O(n)
# Space Complexity: O(1)

class RotateArray:
    def reverse(self, nums: list[int], left: int, right: int):
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

    def rotate(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)

        if n == 0:
            return nums

        k = k % n

        self.reverse(nums, 0, n - 1)
        self.reverse(nums, 0, k - 1)
        self.reverse(nums, k, n - 1)

        return nums


if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5, 6, 7]
    k = 3

    solution = RotateArray()
    result = solution.rotate(nums, k)

    print("Rotated Array:", result)
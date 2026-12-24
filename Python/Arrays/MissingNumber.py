# Problem: Missing Number
# Problem Link: https://leetcode.com/problems/missing-number/
# Approach: Calculate the expected sum and subtract the actual array sum.
# Time Complexity: O(n)
# Space Complexity: O(1)

class MissingNumber:
    def missing_number(self, nums: list[int]) -> int:
        n = len(nums)

        total = n * (n + 1) // 2
        actual_sum = 0

        for num in nums:
            actual_sum += num

        return total - actual_sum


if __name__ == "__main__":
    nums = [3, 0, 1]

    solution = MissingNumber()
    result = solution.missing_number(nums)

    print("Missing Number:", result)
# Problem: Majority Element
# Problem Link: https://leetcode.com/problems/majority-element/
# Approach: Use the Boyer-Moore Voting Algorithm to find the majority element.
# Time Complexity: O(n)
# Space Complexity: O(1)

class MajorityElement:
    def majority_element(self, nums: list[int]) -> int:
        candidate = 0
        count = 0

        for num in nums:
            if count == 0:
                candidate = num

            if num == candidate:
                count += 1
            else:
                count -= 1

        return candidate


if __name__ == "__main__":
    nums = [2, 2, 1, 1, 1, 2, 2]

    solution = MajorityElement()
    result = solution.majority_element(nums)

    print("Majority Element:", result)
# Problem: Product of Array Except Self
# Problem Link: https://leetcode.com/problems/product-of-array-except-self/
# Approach: Calculate prefix and suffix products to obtain the product
# of all elements except the current element.
# Time Complexity: O(n)
# Space Complexity: O(n)

class ProductExceptSelf:
    def product_except_self(self, nums: list[int]) -> list[int]:
        n = len(nums)

        prefix = [1] * n
        suffix = [1] * n
        result = [1] * n

        for i in range(1, n):
            prefix[i] = prefix[i - 1] * nums[i - 1]

        for i in range(n - 2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i + 1]

        for i in range(n):
            result[i] = prefix[i] * suffix[i]

        return result


if __name__ == "__main__":
    nums = [1, 2, 3, 4]

    solution = ProductExceptSelf()
    result = solution.product_except_self(nums)

    print("Product Except Self:", result)
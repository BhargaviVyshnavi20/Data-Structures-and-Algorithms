# Problem: Valid Anagram
# Problem Link: https://leetcode.com/problems/valid-anagram/
# Approach: Use a frequency-count array to compare character occurrences.
# Time Complexity: O(n)
# Space Complexity: O(1)
# Note: Assumes lowercase English letters.

class ValidAnagram:
    def is_anagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        charcount = [0] * 26

        for ch in s:
            charcount[ord(ch) - ord('a')] += 1

        for ch in t:
            charcount[ord(ch) - ord('a')] -= 1

        for count in charcount:
            if count != 0:
                return False

        return True


if __name__ == "__main__":
    s = "anagram"
    t = "nagaram"

    solution = ValidAnagram()
    result = solution.is_anagram(s, t)

    print("Valid Anagram:", result)
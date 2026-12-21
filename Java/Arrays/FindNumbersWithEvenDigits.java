
/*
Problem: Find Numbers with Even Number of Digits
Link: https://leetcode.com/problems/find-numbers-with-even-number-of-digits/

Time Complexity: O(n * d)
Auxiliary Space Complexity: O(1)

Approach:
1. Traverse each number in the array.
2. Count the digits in each number using division by 10.
3. Check whether the digit count is even.
4. Increment the result count if it is even.
5. Return the total count.
*/

class FindNumbersWithEvenDigits {

    static boolean containsEven(int num) {
        int digits = 0;

        while (num > 0) {
            digits++;
            num = num / 10;
        }

        return digits % 2 == 0;
    }

    public int findNumbers(int[] nums) {
        int count = 0;

        for (int i = 0; i < nums.length; i++) {
            if (containsEven(nums[i])) {
                count++;
            }
        }

        return count;
    }

    public static void main(String[] args) {
        FindNumbersWithEvenDigits obj = new FindNumbersWithEvenDigits();

        int[] nums = {12, 345, 2, 6, 7896};

        System.out.println("Even Digit Count: " + obj.findNumbers(nums));
    }
}

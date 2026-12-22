
/*
 * Problem: Sqrt(x)
 * Link: https://leetcode.com/problems/sqrtx/
 * Time Complexity: O(log x)
 * Space Complexity: O(1)
 *
 * Approach:
 * Use Binary Search to find the integer square root.
 * Use long to avoid integer overflow while calculating mid * mid.
 */

public class MySqrt {

    public int mySqrt(int x) {
        if (x < 2) {
            return x;
        }

        int low = 0;
        int high = x / 2;

        while (low <= high) {
            int mid = low + (high - low) / 2;
            long sq = (long) mid * mid;

            if (sq == x) {
                return mid;
            } else if (sq < x) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }

        return high;
    }

    public static void main(String[] args) {
        MySqrt obj = new MySqrt();

        int x = 9;

        int result = obj.mySqrt(x);

        System.out.println("Square root of " + x + " = " + result);
    }
}

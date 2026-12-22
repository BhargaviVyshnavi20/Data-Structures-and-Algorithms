
/*
 * Problem: Guess Number Higher or Lower
 * Link: https://leetcode.com/problems/guess-number-higher-or-lower/
 * Time Complexity: O(log n)
 * Space Complexity: O(1)
 *
 * Approach:
 * Use Binary Search to find the picked number.
 * Based on the guess API response, adjust the search range.
 */

class GuessGame {
    private int pickedNumber = 6;

    public int guess(int num) {
        if (num > pickedNumber) {
            return -1;
        } else if (num < pickedNumber) {
            return 1;
        }
        return 0;
    }
}

public class GuessNumber extends GuessGame {

    public int guessNumber(int n) {
        int low = 1;
        int high = n;

        while (low <= high) {
            int mid = low + (high - low) / 2;
            int res = guess(mid);

            if (res == 0) {
                return mid;
            } else if (res == -1) {
                high = mid - 1;
            } else {
                low = mid + 1;
            }
        }

        return -1;
    }

    public static void main(String[] args) {
        GuessNumber obj = new GuessNumber();

        int n = 10;

        int result = obj.guessNumber(n);

        System.out.println("Picked number = " + result);
    }
}

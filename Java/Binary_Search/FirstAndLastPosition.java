
/*
 * Problem: Find First and Last Position of Element in Sorted Array
 * Link: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
 * Time Complexity: O(log n)
 * Space Complexity: O(1)
 *
 * Approach:
 * Use Binary Search twice to find the first and last occurrence.
 * Adjust the search range after finding the target.
 */

import java.util.Arrays;

public class FirstAndLastPosition {

    static int FL(int[] nums, int target, int low, int high, boolean isFirst) {
        int ans = -1;

        while (low <= high) {
            int mid = low + (high - low) / 2;

            if (nums[mid] == target) {
                ans = mid;

                if (isFirst) {
                    high = mid - 1;
                } else {
                    low = mid + 1;
                }
            } else if (nums[mid] < target) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }

        return ans;
    }

    public int[] searchRange(int[] nums, int target) {
        int low = 0;
        int high = nums.length - 1;

        int start = FL(nums, target, low, high, true);
        int end = FL(nums, target, low, high, false);

        return new int[]{start, end};
    }

    public static void main(String[] args) {
        FirstAndLastPosition obj = new FirstAndLastPosition();

        int[] nums = {5, 7, 7, 8, 8, 10};
        int target = 8;

        int[] result = obj.searchRange(nums, target);

        System.out.println("Array: " + Arrays.toString(nums));
        System.out.println("Target: " + target);
        System.out.println("First and Last Position: " + Arrays.toString(result));
    }
}

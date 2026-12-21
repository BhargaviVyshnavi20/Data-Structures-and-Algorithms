/*
 * Problem: Find First Occurrence of an Element in a Sorted Array
 * Problem Link: https://www.geeksforgeeks.org/dsa/find-first-and-last-occurrence-of-an-element-in-a-sorted-array/
 *
 * Time Complexity: O(log n)
 * Space Complexity: O(1)
 *
 * Approach:
 * Apply binary search on the sorted array.
 * When the target is found, store its index and continue
 * searching in the left half to find the first occurrence.
 */
class FirstOccurrence {

    public int firstSearch(int[] arr, int k) {
        int low = 0;
        int high = arr.length - 1;
        int ans = -1;

        while (low <= high) {
            int mid = low + (high - low) / 2;

            if (arr[mid] == k) {
                ans = mid;
                high = mid - 1;
            } else if (arr[mid] < k) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }

        return ans;
    }

    public static void main(String[] args) {
        FirstOccurrence sol = new FirstOccurrence();

        int[] arr = {2, 4, 4, 4, 4, 6, 7, 8, 9};
        int k = 4;

        int result = sol.firstSearch(arr, k);

        System.out.println("First occurrence of " + k + " is at index: " + result);
    }
}

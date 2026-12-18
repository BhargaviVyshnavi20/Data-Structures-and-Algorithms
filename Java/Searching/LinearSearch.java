
/*
Problem: Linear Search
Link: https://www.geeksforgeeks.org/problems/search-an-element-in-an-array-1587115621/1

Time Complexity:
Best Case: O(1)
Average Case: O(n)
Worst Case: O(n)

Auxiliary Space Complexity: O(1)

Approach:
1. Traverse the array from the first element.
2. Compare each element with the target.
3. If a match is found, return true.
4. If the loop completes without finding the target, return false.
*/

class LinearSearch {

    static int search(int[] arr, int target) {
        int n = arr.length;

        for (int i = 0; i < n; i++) {
            if (arr[i] == target) {
                return i;
            }
        }

        return -1;
    }

    public static void main(String args[]) {
        int[] arr = {85, 96, 7, 4, 25, 3, 6, 58, 55};
        int target = 25;
        System.out.println("Target Found at: " + search(arr, target));
    }
}

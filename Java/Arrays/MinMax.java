import java.util.ArrayList;

/*
 * Problem: Min and Max in Array
 * Link: https://www.geeksforgeeks.org/problems/min-element-in-array/1
 * Time Complexity: O(n)
 * Auxiliary Space Complexity: O(1)
 *
 * Approach:
 * Initialize min and max with the first element.
 * Traverse the array and update minimum and maximum.
 * Return both values in an ArrayList.
 */

class MinMax {
    public ArrayList<Integer> getMinMax(int[] arr) {
        int min = arr[0];
        int max = arr[0];

        for (int i = 1; i < arr.length; i++) {
            if (arr[i] < min) {
                min = arr[i];
            }

            if (arr[i] > max) {
                max = arr[i];
            }
        }

        ArrayList<Integer> result = new ArrayList<>();
        result.add(min);
        result.add(max);

        return result;
    }

    public static void main(String[] args) {
        int arr[] = {9, 4, 15, 3, 25, 2, 6};

        MinMax obj = new MinMax();

        System.out.println("Array: " + java.util.Arrays.toString(arr));
        System.out.println("Minimum and Maximum: " + obj.getMinMax(arr));
    }
}
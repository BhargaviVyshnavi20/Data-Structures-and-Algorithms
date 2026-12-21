public class FloorInSortedArray {
    public int findFloor(int[] arr, int x) {
        if (arr == null || arr.length == 0) {
            return -1;
        }

        int start = 0;
        int end = arr.length - 1;
        int ans = -1;

        while (start <= end) {
            int mid = start + (end - start) / 2;

            if (arr[mid] <= x) {
                ans = mid;       // Candidate floor; look right for last occurrence
                start = mid + 1;
            } else {
                end = mid - 1;
            }
        }

        return ans;
    }

    public static void main(String[] args) {
        FloorInSortedArray sol = new FloorInSortedArray();
        int[] arr = {4, 4, 5, 5, 6, 6, 7, 8, 9, 10, 12, 12, 13, 16, 16, 17, 17, 18, 18, 20};
        int x = 16;

        System.out.println("Floor index: " + sol.findFloor(arr, x));
    }
}
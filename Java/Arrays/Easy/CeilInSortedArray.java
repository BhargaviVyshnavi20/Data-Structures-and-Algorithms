class CeilInSortedArray {
    public int findCeil(int[] arr, int x) {
        if (arr == null || arr.length == 0) {
            return -1;
        }

        int start = 0;
        int end = arr.length - 1;
        int ans = -1;

        while (start <= end) {
            int mid = start + (end - start) / 2;

            if (arr[mid] >= x) {
                ans = mid;
                end = mid - 1;
            } else {
                start = mid + 1;
            }
        }

        return ans;
    }

    public static void main(String[] args) {
        CeilInSortedArray sol = new CeilInSortedArray();
        int[] arr = {4, 4, 5, 5, 6, 6, 7, 8, 9, 10, 12, 12, 13, 16, 16, 17, 17, 18, 18, 20};
        int x = 16;

        int index = sol.findCeil(arr, x);
        System.out.println("Ceiling index: " + index);
    }
}
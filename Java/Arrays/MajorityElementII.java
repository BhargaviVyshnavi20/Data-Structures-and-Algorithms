import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

/*
 * Problem: Majority Element II
 * Problem Link: https://leetcode.com/problems/majority-element-ii/
 * Approach: Use the extended Boyer-Moore Voting Algorithm to find up to
 * two candidates, then verify their frequencies.
 * Time Complexity: O(n)
 * Space Complexity: O(1) auxiliary space, excluding the result list.
 */

public class MajorityElementII {

    public List<Integer> majorityElement(int[] nums) {
        int candidate1 = 0;
        int candidate2 = 1;

        int count1 = 0;
        int count2 = 0;

        for (int num : nums) {
            if (num == candidate1) {
                count1++;
            } else if (num == candidate2) {
                count2++;
            } else if (count1 == 0) {
                candidate1 = num;
                count1 = 1;
            } else if (count2 == 0) {
                candidate2 = num;
                count2 = 1;
            } else {
                count1--;
                count2--;
            }
        }

        count1 = 0;
        count2 = 0;

        for (int num : nums) {
            if (num == candidate1) {
                count1++;
            } else if (num == candidate2) {
                count2++;
            }
        }

        List<Integer> result = new ArrayList<>();
        int n = nums.length;

        if (count1 > n / 3) {
            result.add(candidate1);
        }

        if (count2 > n / 3) {
            result.add(candidate2);
        }

        Collections.sort(result);

        return result;
    }

    public static void main(String[] args) {
        int[] nums = {3, 2, 3};

        MajorityElementII solution = new MajorityElementII();
        List<Integer> result = solution.majorityElement(nums);

        System.out.println("Majority Elements: " + result);
    }
}
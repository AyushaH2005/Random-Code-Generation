public class Solution {
    public int trap(int[] height) {
        int n = height.length;
        if (n == 0) return 0;
        int left = 0;
        int right = (n - 1);
        int left_max = 0;
        int right_max = 0;
        int water_trapped = 0;
        while ((left < right)) {
            if ((height[left] < height[right])) {
                left_max = Math.max(left_max, height[left]);
                water_trapped = (water_trapped + (left_max - height[left]));
                left = (left + 1);
            } else {
                right_max = Math.max(right_max, height[right]);
                water_trapped = (water_trapped + (right_max - height[right]));
                right = (right - 1);
            }
        }
        return water_trapped;
    }

    public static void main(String[] args) {
        Solution sol = new Solution();
        int[] testInput = {4, 2, 0, 3, 2, 5};
        System.out.println("Trapped Water (Java Target Result): " + sol.trap(testInput));
    }
}
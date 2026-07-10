class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        if n == 0: return 0
        left = 0
        right = (n - 1)
        left_max = 0
        right_max = 0
        water_trapped = 0
        while (left < right):
            if (height[left] < height[right]):
                left_max = max(left_max, height[left])
                water_trapped = (water_trapped + (left_max - height[left]))
                left = (left + 1)
            else:
                right_max = max(right_max, height[right])
                water_trapped = (water_trapped + (right_max - height[right]))
                right = (right - 1)
        return water_trapped

if __name__ == "__main__":
    sol = Solution()
    test_input = [4, 2, 0, 3, 2, 5]
    print(f"Trapped Water (Python Target Result): {sol.trap(test_input)}")
#include <stdio.h>
#include <stdbool.h>

int trap(int* height, int n) {
    if (n == 0) return 0;
    int left = 0;
    int right = (n - 1);
    int left_max = 0;
    int right_max = 0;
    int water_trapped = 0;
    while ((left < right)) {
        if ((height[left] < height[right])) {
            left_max = (left_max > height[left] ? left_max : height[left]);
            water_trapped = (water_trapped + (left_max - height[left]));
            left = (left + 1);
        } else {
            right_max = (right_max > height[right] ? right_max : height[right]);
            water_trapped = (water_trapped + (right_max - height[right]));
            right = (right - 1);
        }
    }
    return water_trapped;
}

int main() {
    int test_input[] = {4, 2, 0, 3, 2, 5};
    int result = trap(test_input, 6);
    printf("Trapped Water (C Target Result): %d\n", result);
    return 0;
}
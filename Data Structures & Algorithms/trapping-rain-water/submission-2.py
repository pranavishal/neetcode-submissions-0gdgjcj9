class Solution:
    def trap(self, height: List[int]) -> int:
        # two pointer approach
        left, right = 0, len(height) - 1
        # for left and right, we can keep track of their leftMax and rightMax
        leftMax, rightMax = 0, 0

        total_water = 0
        
        while left < right:
            leftMax, rightMax = max(leftMax, height[left]), max(rightMax, height[right])
            if leftMax <= rightMax:
                total_water += max(0, leftMax - height[left])
                left += 1
            else:
                total_water += max(0, rightMax - height[right])
                right -= 1
        
        return total_water
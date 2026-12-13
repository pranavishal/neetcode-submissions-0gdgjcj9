class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water = float('-inf')
        left = 0
        right = len(heights) - 1

        while left < right:
            curr_water = abs(left - right) * min(heights[left], heights[right])
            max_water = max(max_water, curr_water)
            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1
        
        return max_water

        
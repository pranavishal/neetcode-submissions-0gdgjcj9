class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        curr_num = float('inf')
        sums = []

        for i in range(len(nums)):
            if nums[i] == curr_num:
                continue
            curr_num = nums[i]
            left = i + 1
            right = len(nums) - 1
            left_num, right_num = float('inf'), float('inf')
            while left < right:

                left_num, right_num = nums[left], nums[right]
                curr_sum = left_num + right_num + curr_num

                if curr_sum == 0:
                    sums.append([left_num, right_num, curr_num])
                    while left < right and nums[left] == left_num:
                        left += 1
                    while right > left and nums[right] == right_num:
                        right -= 1
                elif curr_sum < 0:
                    while left < right and nums[left] == left_num:
                        left += 1
                else:
                     while right > left and nums[right] == right_num:
                        right -= 1
            
        return sums
class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        cur_sum = nums[0]
        max_sum = cur_sum
        total_sum = cur_sum
        for num in range(1, len(nums)):
            if cur_sum < 0:
                cur_sum = 0
            cur_sum+=nums[num]
            max_sum = max(cur_sum, max_sum)
            total_sum+=nums[num]
        #end for
        if max_sum < 0: #Global-maximum in flat-array
            return max_sum
        cur_sum = nums[0]
        min_sum = cur_sum
        for num in range(1, len(nums)):
            if cur_sum > 0:
                cur_sum = 0
            cur_sum+=nums[num]
            min_sum = min(cur_sum, min_sum)
        #end for
        #print(max_sum)
        #print(total_sum)
        return max(max_sum, total_sum-min_sum)
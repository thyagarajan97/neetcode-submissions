class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        cur_sum = nums[0]
        max_sum = cur_sum
        for num in nums[1:]:
            if cur_sum < 0:
                cur_sum = 0
            #end if
            cur_sum = cur_sum + num
            max_sum = max(max_sum, cur_sum)
            #print(f'Max-sum: {max_sum}, cur_sum: {cur_sum}')
        #end for
        return max_sum
            


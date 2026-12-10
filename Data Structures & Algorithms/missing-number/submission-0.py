class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        result_1 = 0
        for i in range(len(nums)+1):
            result_1 = result_1^i
        #end for
        result_2 = 0
        for i in range(len(nums)):
            result_2 = result_2^nums[i]
        #end for   
        return result_2 ^ result_1
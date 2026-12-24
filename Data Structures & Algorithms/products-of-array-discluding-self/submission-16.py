class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result_arr = [1] * len(nums)
        # prefix_arr = [1] * len(nums)
        # suffix_arr = [1] * len(nums)
        #prefix calculation
        for i in range(1, len(nums)):
            result_arr[i] = result_arr[i-1] * nums[i-1]
        #end for
        #print(result_arr)
        curr_product = 1
        #suffix calculation
        for i in range(len(nums)-1, -1, -1):
            result_arr[i] = result_arr[i] * curr_product
            curr_product = curr_product * nums[i]
        #end for
        return result_arr
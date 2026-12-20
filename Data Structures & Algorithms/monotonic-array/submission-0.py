class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        #Consider monotonic-increasing
        ret_val = True
        for i in range(1, len(nums)):
            if nums[i-1] > nums[i]:
                ret_val = False
                break
            #end if
        #end for
        if ret_val == True:
            return True
        ret_val = True
        #Consider monotonic decreasing
        for i in range(1, len(nums)):
            if nums[i-1] < nums[i]:
                ret_val = False
                break
            #end if
        #end for     
        return ret_val  
    
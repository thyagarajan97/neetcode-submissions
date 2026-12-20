class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        reqd_mod = nums[0]%2
        if reqd_mod == 0:
            reqd_mod = 1
        else:
            reqd_mod = 0
        for i in range(1, len(nums)):
            if nums[i]%2 != reqd_mod:
                return False
            if reqd_mod == 0:
                reqd_mod = 1
            else:
                reqd_mod = 0
        #end for
        return True
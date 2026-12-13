class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        #target = -1
        result = -1
        while l<=r:
            mid = (l+r)//2
            if target == nums[mid]:
                return mid
            elif target < nums[mid]:
                #Search space to the right needs to be ignored
                result = mid
                r = mid - 1
            else:
                l = mid+1
            #end if
        #end while
        return len(nums) if result == -1 else result
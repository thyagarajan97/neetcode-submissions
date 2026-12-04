class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        min_val = float('inf')
        while l<=r:
            mid = (l+r)//2
            if nums[l] <= nums[mid]:
                #Search space is sorted
                min_val = min(min_val, nums[l])
                l = mid+1
            else:
                #Search space is sorted
                min_val = min(min_val, nums[mid])
                r = mid-1
            #end if
        #end while
        return min_val
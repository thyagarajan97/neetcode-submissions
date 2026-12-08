class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l = -1 #Holds the pointer till where duplicates are removed
        prev = -200
        for r in range(len(nums)):
            if nums[r] != prev: #A duplicate
                l+=1
                nums[l] = nums[r]
            #end if
            prev = nums[r]
        return l + 1
                

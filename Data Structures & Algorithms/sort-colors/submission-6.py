class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        l = -1
        r = len(nums)
        i = 0
        while i < len(nums):
            if nums[i] == 0:
                #swap with left-pointer
                l+=1
                nums[l], nums[i] = nums[i], nums[l]
                print('swapping left')
                i+=1
            elif nums[i] == 2:
                r-=1
                #Swap with right-pointer
                nums[r], nums[i] = nums[i], nums[r]
                print('swapping right')
            #end if
            else:
                i+=1
            if i == r:
                break
        #end for
        #print(nums)


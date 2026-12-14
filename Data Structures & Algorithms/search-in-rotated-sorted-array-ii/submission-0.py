class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        l = 0 
        r = len(nums) - 1
        while l <= r:
            mid = (l+r)//2
            if nums[mid] == target:
                return True
            elif nums[l] == nums[mid] == nums[r]:
                #Decrease the search space
                l+=1
                r-=1
            elif nums[l] <= nums[mid]:
                #Left space is sorted
                if nums[l] <= target < nums[mid]:
                    #number is between left and mid
                    r=mid-1
                else:
                    l=mid+1
            else:
                #Left space is sorted
                if nums[mid] < target < nums[r]:
                    #number is between mid and right
                    l=mid+1
                else:
                    r=mid-1          
                #end if
            #end if
        #end while
        return False
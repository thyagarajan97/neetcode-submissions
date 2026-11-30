class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r=len(height) - 1
        max_l, max_r = 0,0
        result_arr = [0] * len(height)
        while l<=r:
            max_l = max(max_l, height[l])
            max_r = max(max_r, height[r])
            if height[l] <= height[r]:
                #r is taller
                #move l
                result_arr[l] = (min(max_l, max_r) - height[l]) if ((min(max_l, max_r) - height[l]) > 0) else 0
                l+=1
            else:
                #l is taller
                #move r
                result_arr[r] = (min(max_l, max_r) - height[r]) if ((min(max_l, max_r) - height[r]) > 0) else 0
                r-=1
            #end if
        #end while
        return sum(result_arr)
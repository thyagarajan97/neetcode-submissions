class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) -1
        max_area = 0
        while l<=r:
            if heights[l]<=heights[r]:
                area = heights[l] * (r-l)
                l+=1
            else:
                area = heights[r] * (r-l)
                r-=1
            #end if
            max_area = max(area, max_area)
        #end while
        return max_area
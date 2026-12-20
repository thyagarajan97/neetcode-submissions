class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        sorted_heights = heights[:]
        sorted_heights.sort()
        non_equal = 0
        for i in range(len(heights)):
            if heights[i] != sorted_heights[i]:
                non_equal+=1
            #end if
        #end for
        return non_equal
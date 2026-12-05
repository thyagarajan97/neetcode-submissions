class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        temp_stack = []
        #result_arr = [0] * len(heights)
        heights.append(0) #Append a 0 to the heights array to make the calculation easier
        max_area = 0
        for i in range(len(heights)):
            while temp_stack and heights[i] < heights[temp_stack[-1]]:
                #The incoming element is the first smaller bar to the right i.e the nse
                right_boundary = i
                curr_index = temp_stack.pop()
                # The new top of the stack is the first smaller bar to the left i.e the pse
                left_boundary = temp_stack[-1] if temp_stack else -1 
                area = (right_boundary - left_boundary - 1) * heights[curr_index]
                #result_arr[curr_index] = area
                max_area = max(area, max_area)
            #end while
            temp_stack.append(i)
        #end for
        #print(f'Result_arr: {result_arr}')
        return max_area
#end class
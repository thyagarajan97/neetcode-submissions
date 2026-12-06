class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def quick_sort(input_arr):
            if len(input_arr) < 2:
                return input_arr
            l = 0
            r = len(input_arr) - 1
            mid = (l+r)//2
            mid_arr = [elem for elem in nums if elem == input_arr[mid]]
            gt = [elem for elem in input_arr if elem > input_arr[mid]]
            lt = [elem for elem in input_arr if elem < input_arr[mid]]
            return quick_sort(lt) + mid_arr + quick_sort(gt)
        #end def
        result = quick_sort(nums)
        return result
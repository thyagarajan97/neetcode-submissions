class Solution:
    from collections import Counter
    def findLucky(self, arr: List[int]) -> int:
        count_arr = Counter(arr)
        #In python the dict is sorted by default
        count_arr = sorted(count_arr.items(), key=lambda x: x[0], reverse = True)
        for key, val in count_arr:
            if key == val:
                return key
        #end for
        #print(count_arr)
        return -1
from collections import defaultdict
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_map = defaultdict(int)
        prefix_map[0]+=1
        cur_sum = 0
        result_count = 0
        for num in nums:
            cur_sum+=num
            if (cur_sum-k) in prefix_map.keys():
                result_count+=prefix_map[cur_sum-k]
            #end if
            prefix_map[cur_sum]+=1 #Increment the count
        #end for
        return result_count


class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        hash_map = dict()
        for index, elem in enumerate(nums):
            if hash_map.get(elem) is None:
                #Seeing for 1st time
                hash_map[elem] = index
            else:
                #Seeing it again
                if abs(hash_map[elem] - index) <= k:
                    return True
                #end if
                hash_map[elem] = index
            #end if
        #end for
        return False



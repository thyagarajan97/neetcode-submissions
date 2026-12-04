from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        freq_dict = defaultdict(int)
        max_len = 0
        for r in range(len(s)):
            freq_dict[s[r]]+=1
            while (r-l+1) - max(freq_dict.values()) > k:
                #slide the window
                freq_dict[s[l]]-=1
                l+=1
            #end while
            max_len = max(max_len, r-l+1)
        #end for
        return max_len
            



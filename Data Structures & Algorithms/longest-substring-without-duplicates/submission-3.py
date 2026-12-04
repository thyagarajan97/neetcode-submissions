class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        temp_set = set()
        l = 0
        max_len = 0
        for r in range(len(s)):
            while s[r] in temp_set:
                temp_set.remove(s[l])
                l+=1
            #end while
            temp_set.add(s[r])
            max_len = max(r-l+1, max_len)
        #end for
        return max_len
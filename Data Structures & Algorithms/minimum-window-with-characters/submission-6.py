from collections import Counter, defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        ret_string = ""
        t_map = Counter(t)
        best_l_index = 0
        best_r_index = 0
        min_string_len = float('inf')
        s_map = defaultdict(int)
        matches_count_reqd = len(t_map)
        match_count = 0
        l = 0
        for r in range(len(s)):
            s_map[s[r]]+=1 #Adding to the window -> Expanding the window
            #print(f'Current-window-str: {s[l:r+1]}')
            #Check if the match is done
            if s_map[s[r]] == t_map[s[r]]:
                #print(f'Matched a char, incrementing match-freq')
                match_count+=1
            #end if
            #Shrink till match is no-longer possible
            while match_count == matches_count_reqd:
                #print(f'Fully-matched: {s[l:r+1]}, shrinking from left, {min_string_len}')
                window_len = r-l+1
                #update min-length
                if window_len < min_string_len:
                    min_string_len = window_len
                    best_l_index = l
                    best_r_index = r+1
                #Sliding the window forward
                s_map[s[l]] -= 1
                if s_map[s[l]] < t_map[s[l]]:
                    match_count-=1
                l+=1
            #end while
            #end if
        #end for
        return "" if min_string_len == 0 else s[best_l_index: best_r_index]


        

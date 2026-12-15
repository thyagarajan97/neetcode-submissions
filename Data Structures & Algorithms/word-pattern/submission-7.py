class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        dict_char_word_map = dict()
        s_list = s.split()
        if len(s_list) != len(pattern):
            return False
        for i in range(len(s_list)):
            dict_char_word_map[pattern[i]] = s_list[i]
            #end if
        #end for
        if len(dict_char_word_map.keys()) != len(set(dict_char_word_map.values())):
            return False

        temp_list = []
        for char in pattern:
            temp_list.append(dict_char_word_map[char])
        #end for
        return " ".join(temp_list) == s
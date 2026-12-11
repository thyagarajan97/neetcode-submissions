class Solution:
    def reverseBits(self, n: int) -> int:
        bin_prefixed = bin(n) #Converting to binary-format will give as 0b<binary-format>
        char = '0'
        temp_str = f"{bin_prefixed[2:]:{char}>{32}}" 
        #print(temp_str)
        #print(temp_str)
        return int(temp_str[::-1], 2)
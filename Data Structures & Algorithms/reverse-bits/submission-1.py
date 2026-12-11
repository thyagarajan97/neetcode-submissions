class Solution:
    def reverseBits(self, n: int) -> int:
        width = 32
        char = '0'
        binary_format = f"{n:b}"
        temp_str = f"{binary_format:{char}>{width}}"
        #print(temp_str)
        temp_str = temp_str[::-1]
        #print(temp_str)
        return int(temp_str, 2)
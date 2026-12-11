class Solution:
    def reverseBits(self, n: int) -> int:
        temp_str = f"{n:0>32b}" # Give the binary-representation 'b' and fill with 0's on the left until length of str = 32
        #Reverse the string and convert back to decimal
        return int(temp_str[::-1], 2)
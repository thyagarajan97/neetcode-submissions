class Solution:
    def hammingWeight(self, n: int) -> int:
        no_of_ones = 0
        while n > 0:
            bit = n & 1   # Get the current rightmost bit (1 or 0)
            if bit:
                no_of_ones+=1
            n >>= 1       # Right-shift by 1 for the next iteration
        #end while
        return no_of_ones
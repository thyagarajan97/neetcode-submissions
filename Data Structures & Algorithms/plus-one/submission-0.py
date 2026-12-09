class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        result_arr = [0] * len(digits)
        cur_carry = 1
        for i in range(len(digits)-1 , -1, -1):
            sum_val,cur_carry = (digits[i] + cur_carry)%10,(digits[i] + cur_carry)//10
            #print(f'sum: {sum_val},carry {cur_carry}')
            result_arr[i] = sum_val
        #end for
        #print(result_arr)
        if cur_carry > 0:
            result_arr = [cur_carry] + result_arr
            return result_arr
        else:
            return result_arr
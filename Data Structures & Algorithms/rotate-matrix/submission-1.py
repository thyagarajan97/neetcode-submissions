class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        #Taking transpose of matrix
        for i in range(len(matrix)):
            for j in range(i+1, len(matrix)):
                #It is i + 1 to avoid transposing multiple times
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
            #end for
        #end for
        #print(matrix)
        #Flip horizontally
        for i in range(len(matrix)):
            for j in range(len(matrix)//2):
                #print(f'i={i},j={j}, len(matrix) - 1 - i = {len(matrix) - 1 - i}')
                matrix[i][j], matrix[i][len(matrix) - 1 - j] = matrix[i][len(matrix) - 1 - j], matrix[i][j]
            #end for
        #end for
        #print(matrix)
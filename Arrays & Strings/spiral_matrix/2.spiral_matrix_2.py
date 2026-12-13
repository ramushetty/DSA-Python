# Given a positive integer n, generate an n x n matrix filled with elements from 1 to n2 in spiral order.
# Input: n = 3
# Output: [[1,2,3],[8,9,4],[7,6,5]]

def generateMatrix(self, n: int) -> list[list[int]]:
    matrix = [[0]*n for _ in range(n)]

    top = 0
    left = 0
    right = n-1
    bottom = n-1
    num = 1

    while left <= right and top <= bottom:

        for i in range(left,right+1):
            matrix[top][i] = num
            num+=1
        top += 1
        for j in range(top,bottom+1):
            matrix[j][right] = num
            num +=1
        right -=1
        if top <= bottom:
            for k in range(right,left-1,-1):
                matrix[bottom][k] = num
                num+=1
            bottom -= 1
        if left <= right:
            for l in range(bottom, top -1,-1):
                matrix[l][left] = num
                num += 1
            left +=1
    return matrix

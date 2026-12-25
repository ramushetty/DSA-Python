# Input: matrix = [[1,1,1],[1,0,1],[1,1,1]]
# Output: [[1,0,1],[0,0,0],[1,0,1]]


# def setZeros(matrix):
#     m = len(matrix)
#     n = len(matrix[0])

#     cols = [0]*n
#     rows = [0]*m

#     for i in range(m):
#         for j in range(n):
#             if matrix[i][j] == 0:
#                 cols[j] =  1
#                 rows[i] = 1
#     for i in range(m):
#         for j in range(n):
#             if cols[j] or rows[i]:
#                 matrix[i][j] = 0

def setZeroes(matrix: List[List[int]]) -> None:
    """
    Do not return anything, modify matrix in-place instead.
    """
    rows = len(matrix)
    cols = len(matrix[0])

    firstRowImpacted = False
    firstColImpacted = False

    for i in range(cols):
        if matrix[0][i] == 0:
            firstRowImpacted = True
    for j in range(rows):
        if matrix[j][0] == 0:
            firstColImpacted = True
    
    for i in range(1,rows):
        for j in range(1,cols):
            if matrix[i][j] == 0:
                matrix[i][0] = 0
                matrix[0][j] = 0

    for i in  range(1,rows):
        for j in range(1,cols):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0
    if firstRowImpacted:
        for i in range(cols):
            matrix[0][i] = 0

    if firstColImpacted:
        for j in range(rows):
            matrix[j][0] = 0
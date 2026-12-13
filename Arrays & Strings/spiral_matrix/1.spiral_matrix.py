# Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
# Output: [1,2,3,6,9,8,7,4,5]

# [[1,2,3],
#  [4,5,6],
#  [7,8,9]]

def spiral_matrix(matrix):
    top = 0
    bottom = len(matrix)-1
    left = 0
    right = len(matrix[0])-1
    output = []
    while left <= right and top <= bottom:
        for i in range(left,right+1):
            output.append(matrix[top][i])
        top += 1
        for j in range(top,bottom+1):
            output.append(matrix[j][right])
        right -=1
        if top <= bottom:
            for k in range(right,left-1,-1):
                output.append(matrix[bottom][k])
            bottom -=1
        if left <= right:
            for l in range(bottom,top-1,-1):
                output.append(matrix[l][left])
            left +=1    
    return output
print(spiral_matrix([[1,2,3],[4,5,6],[7,8,9]]))
print(spiral_matrix([[1,2,3,4],[5,6,7,8],[9,10,11,12]]))
print(spiral_matrix([[7],[9],[6]]))

# Write your solution here
def row_sums(my_matrix: list):
    for i in range(len(my_matrix)):
        sum = 0
        for j in range(len(my_matrix[i])):
            sum = sum + my_matrix[i][j]
        
        my_matrix[i].append(sum)




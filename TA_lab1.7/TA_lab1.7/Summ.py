import time

def sum_mat(mat1, mat2):
    if len(mat1) != len(mat2) or len(mat1[0]) != len(mat2[0]):
        raise ValueError("Матриці повинні бути однакового розміру")
    
    result = [[0 for _ in range(len(mat1[0]))] for _ in range(len(mat1))]
    
    for i in range(len(mat1)):
        for j in range(len(mat1[0])):
            result[i][j] = mat1[i][j] + mat2[i][j]
    
    return result

n = 10

mat_1 = [[i + j for j in range(n)] for i in range(n)]
mat_2 = [[i * j for j in range(n)] for i in range(n)]

start = time.time()
result = sum_mat(mat_1, mat_2)
end = time.time()

print("Time taken: ", (end - start) * 1000)




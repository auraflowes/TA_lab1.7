import time

def mult_mat(mat1, mat2):
    if len(mat1[0]) != len(mat2):
        raise ValueError("Кількість стовпців першої матриці повинна бути рівною кількості рядків другої матриці")
    
    result = [[0 for _ in range(len(mat2[0]))] for _ in range(len(mat1))]
    
    for i in range(len(mat1)):
        for j in range(len(mat2[0])):
            for k in range(len(mat2)):
                result[i][j] += mat1[i][k] * mat2[k][j]
    
    return result

n = 100
mat_1 = [[i + j for j in range(n)] for i in range(n)]
mat_2 = [[i * j for j in range(n)] for i in range(n)]

start = time.time()
result = mult_mat(mat_1, mat_2)
end = time.time()

print("Time taken: ", (end - start) * 1000)

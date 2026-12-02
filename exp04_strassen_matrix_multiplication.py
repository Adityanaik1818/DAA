# Experiment 4: Strassen's Matrix Multiplication (Divide and Conquer)

def add(A, B):
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]

def sub(A, B):
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]

def split(M):
    """Split matrix M into four equal quadrants."""
    n = len(M) // 2
    A11 = [row[:n] for row in M[:n]]
    A12 = [row[n:] for row in M[:n]]
    A21 = [row[:n] for row in M[n:]]
    A22 = [row[n:] for row in M[n:]]
    return A11, A12, A21, A22

def strassen(A, B):
    """Multiply square matrices A and B (size a power of 2)."""
    n = len(A)
    if n == 1:
        return [[A[0][0] * B[0][0]]]
    A11, A12, A21, A22 = split(A)
    B11, B12, B21, B22 = split(B)

    M1 = strassen(add(A11, A22), add(B11, B22))
    M2 = strassen(add(A21, A22), B11)
    M3 = strassen(A11, sub(B12, B22))
    M4 = strassen(A22, sub(B21, B11))
    M5 = strassen(add(A11, A12), B22)
    M6 = strassen(sub(A21, A11), add(B11, B12))
    M7 = strassen(sub(A12, A22), add(B21, B22))

    C11 = add(sub(add(M1, M4), M5), M7)
    C12 = add(M3, M5)
    C21 = add(M2, M4)
    C22 = add(sub(add(M1, M3), M2), M6)

    half = n // 2
    C = [[0] * n for _ in range(n)]
    for i in range(half):
        for j in range(half):
            C[i][j] = C11[i][j]
            C[i][j + half] = C12[i][j]
            C[i + half][j] = C21[i][j]
            C[i + half][j + half] = C22[i][j]
    return C

def print_matrix(name, M):
    print(name)
    for row in M:
        print(" ", row)

A = [[2, 4, 1, 3],
     [5, 7, 2, 6],
     [8, 1, 9, 4],
     [3, 6, 5, 2]]
B = [[1, 3, 2, 0],
     [4, 1, 5, 2],
     [0, 2, 1, 6],
     [3, 5, 4, 1]]

print_matrix("Matrix A:", A)
print_matrix("Matrix B:", B)
C = strassen(A, B)
print_matrix("Product C = A x B (Strassen):", C)

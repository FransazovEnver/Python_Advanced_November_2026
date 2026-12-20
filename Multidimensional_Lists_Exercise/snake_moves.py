from collections import deque

rows, cols = map(int, input().split())
string = deque(input())

matrix = []

for row_index in range(rows):
    matrix.append([""] * cols)
    for col_index in range(cols):
        if row_index % 2 == 0:
            matrix[row_index][col_index] = string[0]
        else:
            matrix[row_index][- 1 - col_index] = string[0]
        string.rotate(- 1)

for row in matrix:
    print(*row, sep="")
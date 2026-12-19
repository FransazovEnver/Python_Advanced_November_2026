number = int(input())

matrix = []

for i in range(number):
    data = [int(el) for el in input().split()]
    matrix.append(data)

principal_sum = 0
secondary_sum = 0
for row_index in range(number):
    for col_index in range(number):
        if row_index == col_index:
            principal_sum += matrix[row_index][col_index]
        if (row_index + col_index) == (number - 1):
            secondary_sum += matrix[row_index][col_index]

print(principal_sum)
print(secondary_sum)

###second solution

for index in range(number):
    principal_sum += matrix[index][index]

print(principal_sum)
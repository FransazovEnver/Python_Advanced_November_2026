number = int(input())
matrix = [[int(x) for x in input().split()] for _ in range(number)]

primary_sum = sum(matrix[i][i] for i in range(number))
secondary_sum = sum(matrix[i][- 1 - i] for i in range(number))

print(abs(primary_sum - secondary_sum))

number = int(input())

matrix = []

for _ in range(number):
    data = list(input())
    matrix.append(data)

searched_symbol = input()

position = None

for index_row in range(number):
    for index_col in range(number):
        if matrix[index_row][index_col] == searched_symbol:
            position = (index_row, index_col)
            print(position)
            exit()

print(f"{searched_symbol} does not occur in the matrix")
def is_coordinates_valid(rows1, cols1, rows2, cols2, row_index, col_index) -> int:
    return 0 <= rows1 < row_index and 0 <= cols1 < col_index and 0 <= rows2 < row_index and 0 <= cols2 < col_index

rows, cols = map(int, input().split())

matrix = [input().split() for _ in range(rows)]

while True:
    line = input()
    if line == "END":
        break

    command = line.split()

    if command[0] != "swap" or len(command) != 5:
        print("Invalid input!")
        continue

    ro1, co1, ro2, co2 = [int(x) for x in command[1:]]
    if is_coordinates_valid(ro1, co1, ro2, co2, rows, cols):
        matrix[ro1][co1], matrix[ro2][co2] = matrix[ro2][co2], matrix[ro1][co1]
        for row in matrix:
            print(*row)
    else:
        print("Invalid input!")
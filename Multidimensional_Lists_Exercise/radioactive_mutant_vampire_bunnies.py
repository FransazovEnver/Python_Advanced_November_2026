rows, cols = map(int, input().split())

matrix = []
p_row, p_col = 0, 0
bunnies = set()
has_won = False

for row in range(rows):
    matrix.append(list(input()))
    for col in range(cols):
        if matrix[row][col] == "P":
            p_row, p_col = row, col
            matrix[row][col] = "."
        elif matrix [row][col] == "B":
            bunnies.add((row, col))

moves = {
    "U": (- 1, 0),
    "D": (1, 0),
    "L": (0, -1),
    "R": (0, 1)
}

commands = input()

def spread_bunnies(ma, bunnies_set):
    new_bunnies = set()
    for b_row, b_col in bunnies_set:
        for dr, dc in moves.values():
            new_r, new_c = b_row + dr, b_col + dc
            if 0 <= new_r < len(ma) and 0 <= new_c < len(ma[0]):
                ma[new_r][new_c] = "B"
                new_bunnies.add((new_r, new_c))
    return bunnies_set | new_bunnies

for command in commands:
    dr, dc = moves[command]
    new_p_row, new_p_col = p_row + dr, p_col + dc

    bunnies = spread_bunnies(matrix, bunnies)

    if not (0 <= new_p_row < rows and 0 <= new_p_col < cols):
        has_won = True
        break

    p_row, p_col = new_p_row, new_p_col

    if matrix[p_row][p_col] == "B":
        break

for row in matrix:
    print(*row, sep="")

print(f"{'won' if has_won else 'dead'}: {p_row} {p_col}")

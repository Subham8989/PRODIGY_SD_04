def print_grid(grid):
    print("+-------+-------+-------+")
    for i, row in enumerate(grid):
        if i > 0 and i % 3 == 0:
            print("+-------+-------+-------+")
        row_str = "| "
        for j, num in enumerate(row):
            if j > 0 and j % 3 == 0:
                row_str += "| "
            row_str += (str(num) if num != 0 else ".") + " "
        print(row_str + "|")
    print("+-------+-------+-------+")


def is_valid(grid, row, col, num):
    if num in grid[row]:
        return False

    if num in [grid[r][col] for r in range(9)]:
        return False

    box_row, box_col = 3 * (row // 3), 3 * (col // 3)
    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            if grid[r][c] == num:
                return False

    return True


def find_empty(grid):
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return r, c
    return None


def solve(grid):
    empty = find_empty(grid)
    if not empty:
        return True  

    row, col = empty

    for num in range(1, 10):
        if is_valid(grid, row, col, num):
            grid[row][col] = num

            if solve(grid):
                return True

            grid[row][col] = 0  

    return False 


def solve_sudoku(grid):
    print("Unsolved Sudoku:")
    print_grid(grid)

    if solve(grid):
        print("\n✅ Solved Sudoku:")
        print_grid(grid)
    else:
        print("\n❌ No solution exists for this puzzle.")


puzzle = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

solve_sudoku(puzzle)
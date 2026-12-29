from pathlib import Path


def count_squares(grid):
    if not grid:
        return 0

    column_count = len(grid[0])
    if any(len(row) != column_count for row in grid):
        raise ValueError("Grid rows must have equal length")

    square_count = 0
    max_side = min(len(grid), column_count) - 1

    for side in range(1, max_side + 1):
        for row in range(len(grid) - side):
            for column in range(column_count - side):
                if (
                    grid[row][column] == "#"
                    and grid[row][column + side] == "#"
                    and grid[row + side][column] == "#"
                    and grid[row + side][column + side] == "#"
                ):
                    square_count += 1

    return square_count


def count_rotated_squares(grid):
    if not grid:
        return 0

    column_count = len(grid[0])
    if any(len(row) != column_count for row in grid):
        raise ValueError("Grid rows must have equal length")

    trees = [
        (row, column)
        for row in range(len(grid))
        for column in range(column_count)
        if grid[row][column] == "#"
    ]
    squares = set()

    for first_index, (first_row, first_column) in enumerate(trees):
        for second_row, second_column in trees[first_index + 1 :]:
            row_delta = second_row - first_row
            column_delta = second_column - first_column

            for row_offset, column_offset in (
                (-column_delta, row_delta),
                (column_delta, -row_delta),
            ):
                third = (
                    first_row + row_offset,
                    first_column + column_offset,
                )
                fourth = (
                    second_row + row_offset,
                    second_column + column_offset,
                )
                if (
                    0 <= third[0] < len(grid)
                    and 0 <= third[1] < column_count
                    and 0 <= fourth[0] < len(grid)
                    and 0 <= fourth[1] < column_count
                    and grid[third[0]][third[1]] == "#"
                    and grid[fourth[0]][fourth[1]] == "#"
                ):
                    squares.add(
                        tuple(
                            sorted(
                                (
                                    (first_row, first_column),
                                    (second_row, second_column),
                                    third,
                                    fourth,
                                )
                            )
                        )
                    )

            if row_delta % 2 == 0 and column_delta % 2 == 0:
                midpoint_row = first_row + row_delta // 2
                midpoint_column = first_column + column_delta // 2
                third = (
                    midpoint_row - column_delta // 2,
                    midpoint_column + row_delta // 2,
                )
                fourth = (
                    midpoint_row + column_delta // 2,
                    midpoint_column - row_delta // 2,
                )
                if (
                    0 <= third[0] < len(grid)
                    and 0 <= third[1] < column_count
                    and 0 <= fourth[0] < len(grid)
                    and 0 <= fourth[1] < column_count
                    and grid[third[0]][third[1]] == "#"
                    and grid[fourth[0]][fourth[1]] == "#"
                ):
                    squares.add(
                        tuple(
                            sorted(
                                (
                                    (first_row, first_column),
                                    (second_row, second_column),
                                    third,
                                    fourth,
                                )
                            )
                        )
                    )

    return len(squares)


if __name__ == "__main__":
    input_file = Path(__file__).parent / "input.txt"
    input_text = input_file.read_text().strip()
    grid = input_text.splitlines()

    # Part 1: Count the number of tree squares in the grid
    print(f"Part 1: Number of grid-aligned squares: {count_squares(grid)}")

    # Part 2: Count the number of tree squares in the grid but now, we will consider rotated squares as well
    print(f"Part 2: Number of squares at any rotation: {count_rotated_squares(grid)}")

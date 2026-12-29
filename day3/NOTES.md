# Day 3: Foggy Forest - Notes

## Problem summary

The input is a rectangular grid of trees (`#`) and ground (`.`).

- **Part 1:** Count every square whose four corners are trees and whose sides are horizontal/vertical.
- **Part 2:** Count every square whose four corners are trees, regardless of rotation.

The same square is counted only once. A square can have any positive side length that fits in the grid.

## Key observation

For a square, any two adjacent corners are a pair of trees with a vector between them:

```text
(row_delta, column_delta)
```

A 90-degree rotation of that vector gives the perpendicular side:

```text
(-column_delta, row_delta)
```

If `A` and `B` are adjacent corners, then:

```text
C = A + perpendicular
D = B + perpendicular
```

creates a square with corners `A`, `B`, `C`, and `D`.

The other 90-degree rotation:

```text
(column_delta, -row_delta)
```

creates the mirror-image square on the other side of `A-B`.

This is the main idea behind the rotated-square solution.

## Part 1 solution

`count_squares(grid)` checks every possible axis-aligned square side length.

For a side length `side`:

```text
top-left = (row, column)
top-right = (row, column + side)
bottom-left = (row + side, column)
bottom-right = (row + side, column + side)
```

It increments the count when all four positions contain `#`.

The loop only starts at positions where a full square can fit:

```python
for row in range(len(grid) - side):
    for column in range(column_count - side):
```

The `- side` is intentional. For a side length of 1, the last valid top-left row is `len(grid) - 2`, because the bottom row is `row + 1`.

## Part 2 solution

`count_rotated_squares(grid)` collects every tree coordinate:

```python
trees = [(row, column) ... if grid[row][column] == "#"]
```

It then considers every pair of trees `A` and `B`.

For each pair:

```text
row_delta = B.row - A.row
column_delta = B.column - A.column
```

The code generates two perpendicular offsets:

```text
(-column_delta, row_delta)
(column_delta, -row_delta)
```

For each offset, it calculates:

```text
third = A + offset
fourth = B + offset
```

If both positions are in bounds and contain `#`, the four coordinates form a square. The four coordinates are sorted and stored in a `set`, so duplicate detections are counted once.

### Why every square can be found

Choose any adjacent pair of corners in a square. Their coordinate difference is the side vector. The code rotates that side vector by 90 degrees in both directions and checks for the other two corners.

Therefore, every square has at least one adjacent tree pair that can produce it.

The set of sorted coordinates is important because the same square can be found from:

- either adjacent side pair,
- either direction of the pair,
- or a different construction path.

Without deduplication, the same square could be counted multiple times.

## Diagonal-pair branch

The code also has a branch for a pair of trees that might be opposite corners (a diagonal) of a square.

When `row_delta` and `column_delta` are both even, the pair has an integer midpoint:

```text
midpoint = A + (B - A) / 2
```

The code uses half the perpendicular diagonal vector to calculate the other two corners:

```text
third = midpoint - (column_delta / 2, -row_delta / 2)
fourth = midpoint + (column_delta / 2, -row_delta / 2)
```

It checks those positions and adds the square to the set if both are trees.

This branch is extra defensive/alternative construction. Any square can already be found by choosing an adjacent pair of corners, as described above. The diagonal branch is not required for correctness, and it only handles pairs whose row and column differences are both even. The adjacent-pair construction handles the general rotated-square case.

## Input validation

Both functions:

- Return `0` for an empty grid.
- Raise `ValueError` if rows have different lengths.

The current input is rectangular, so validation does not affect the puzzle answer.

## Complexity

### Part 1

For each side length:

```text
O(side_count * rows * columns)
```

In the worst case, the side count is `min(rows, columns)`, so it is roughly:

```text
O(min(rows, columns) * rows * columns)
```

The input is only 141 x 141, so this is small enough.

### Part 2

The code first collects `T` trees.

It checks every pair of trees:

```text
O(T^2)
```

For each pair, it performs a constant number of coordinate calculations and checks. The set stores up to one entry per distinct square.

The current input has 1,516 trees, so checking all pairs is still practical.

## Edge cases and pitfalls

- Empty grid: return `0`.
- Ragged grid: raise `ValueError`.
- A single tree: no square.
- A 1 x 1 grid containing `#`: no square because a square needs four corners.
- `#` at all four corners of a 1 x 1 cell: a side length 1 square.
- A square may be large, but all four corners must fit in the grid.
- For rotated squares, coordinate vectors are not limited to horizontal/vertical directions.
- The row/column coordinate order is `(row, column)`, so a 90-degree rotation uses `(-column_delta, row_delta)`.
- A square can be detected from multiple pairs; the sorted-coordinate `set` prevents duplicate counts.
- Axis-aligned squares are included in Part 2. The rotated-square solution is a superset of Part 1.

## Current puzzle answers

The current `input.txt` is 141 rows by 141 columns and contains 1,516 trees.

Running `day3/main.py` produced:

```text
Part 1: Number of grid-aligned squares: 371
Part 2: Number of squares at any rotation: 1907
```

## Sample checks

The problem's small examples are consistent with the current code:

- A 5 x 5 sample with one square: Part 1 = 1, Part 2 = 1.
- The 5 x 5 `#.###` sample: Part 1 = 1, Part 2 = 5.
- The 5 x 5 `#.#.#` example: Part 1 = 5, Part 2 = 6.
- A 7 x 7 all-tree grid: Part 1 = 91, Part 2 = 196.

The 7 x 7 all-tree result is useful because it confirms that:

- Part 1 counts all 91 axis-aligned squares of every side length.
- Part 2 counts all 196 possible squares at all rotations.

# Day 1: Dusty Shed - Notes

## Problem summary

The input is a list of container ID numbers.

- **Part 1:** Find the three most common distinct IDs and multiply them.
- **Part 2:** Find the three least common distinct IDs and multiply them.

The count is the number of occurrences of each ID. The result is the product of the selected IDs, not the product of their counts.

## Key observation

The puzzle is a frequency-counting problem. A dictionary or `Counter` can map each ID to its number of occurrences.

For example, in the sample:

```text
57 57 55 57 76 78 57 45 43 78 43 76 43 78 57 45 57 76 43 43 76
```

the counts are:

```text
57 -> 5
43 -> 5
76 -> 5
78 -> 3
45 -> 2
55 -> 1
```

The three most common IDs are `57`, `76`, and `43`, and:

```text
57 * 76 * 43 = 186276
```

The three least common IDs are `55`, `45`, and `78`, and:

```text
55 * 45 * 78 = 193050
```

## Part 1 solution

The code reads every input line as an integer:

```python
input_text = list(map(int, input_path.read_text().splitlines()))
```

It creates a `Counter`:

```python
counter = Counter(input_text)
```

`Counter.most_common(3)` returns the three `(id, count)` pairs with the largest counts:

```python
most_common_ids = counter.most_common(3)
```

The code selects the ID from each pair, using `[0]`, and multiplies them:

```python
product_of_most_common_ids = (
    most_common_ids[0][0]
    * most_common_ids[1][0]
    * most_common_ids[2][0]
)
```

## Part 2 solution

The code uses the same `Counter`.

`counter.most_common()` returns every `(id, count)` pair in descending count order.

The slice:

```python
counter.most_common()[:-4:-1]
```

returns the last three pairs in reverse order.

Why this works:

- `most_common()` is ordered from largest count to smallest count.
- The last three pairs therefore have the three smallest counts.
- `[::-1]` reverses the list.
- `:-4` limits the reversed slice to the first three entries.

So the selected list is:

```text
least common, next least common, next next least common
```

The code multiplies the IDs in the same way as Part 1.

## Tie behavior

`Counter.most_common()` preserves insertion order when counts are tied.

For Part 1, if several IDs have the same count at the third-place boundary, the first inserted ID is chosen by `most_common(3)`.

For Part 2, the slice reverses the full descending list. Therefore, among equal least counts, the later inserted ID may appear first.

This tie behavior does not affect the current puzzle answer because the selected IDs are unambiguous:

- The top three current IDs are `617`, `107`, and `551`.
- `107` and `551` tie at count 6, but both are selected.
- The least three current IDs are `354`, `883`, and `911`.
- `354` and `883` tie at count 1, and both are selected.

If a puzzle had a tie at a selection boundary where not all tied IDs fit, the problem would need an additional tie-breaking rule. The current input does not require one.

## Current input details

The current `input.txt` contains:

```text
1,972 IDs
500 distinct IDs
```

Current frequency details:

```text
617 -> 7 occurrences
107 -> 6 occurrences
551 -> 6 occurrences
354 -> 1 occurrence
883 -> 1 occurrence
911 -> 2 occurrences
```

## Current puzzle answers

Running `day1/main.py` produced:

```text
Part 1: Product of the three most common IDs: 36376469
Part 2: Product of the three least common IDs: 284762202
```

Verification:

```text
617 * 107 * 551 = 36376469
354 * 883 * 911 = 284762202
```

## Edge cases

- Empty input: `Counter` is empty. `most_common(3)` has fewer than three entries, and the code would index a missing entry, raising `IndexError`.
- Fewer than three distinct IDs: the code assumes at least three IDs exist.
- Fewer than three total entries: the code also assumes at least three entries.
- A count tie: `Counter.most_common()` uses insertion order.
- Negative IDs: `int()` accepts negative integers, and the frequency logic still works.
- Duplicate IDs: counted normally.
- Blank input lines: `int("")` would raise `ValueError`.

The current puzzle input has enough entries and enough distinct IDs, so none of these edge cases affect the answer.

## Complexity

Let `N` be the number of input IDs and `D` be the number of distinct IDs.

### Counting

Each input ID is inserted into the `Counter`:

```text
O(N)
```

average case for dictionary/hash-table operations.

### Finding the top three

`Counter.most_common(3)` returns the three largest counts:

```text
O(D log 3) = O(D)
```

for this fixed size of 3.

### Finding the least three

`counter.most_common()` constructs all frequency pairs in descending count order:

```text
O(D log D)
```

in the general case. The final slice is constant-size.

The current input is small, so this is more than enough.

## Sample checks

The problem's sample:

```text
Most common: 57, 76, 43
Product: 186276

Least common: 55, 45, 78
Product: 193050
```

The current code produces those values for the sample.

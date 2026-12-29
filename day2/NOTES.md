# Day 2: Fulminating Farmland - Notes

## Problem summary

The input is a long string of instructions made from:

```text
r o y g b v
```

The waypoints repeat in a circular sequence:

```text
roygbvroygbvroygbv...
```

The robot starts at a red waypoint.

For each instruction:

- The instruction says which color waypoint to visit next.
- The robot always travels to the next occurrence of that color.
- The distance is the number of waypoint steps to that next occurrence.
- The robot's current position changes to that target color.

The total distance is the sum of all instruction distances.

- **Part 1:** Follow the instructions exactly and calculate the total distance.
- **Part 2:** Rearrange the same instructions to maximize the total distance, then calculate it.

## Circular distance rule

The six waypoint positions are:

```text
r = 0
o = 1
y = 2
g = 3
b = 4
v = 5
```

For a current position `current` and target position `target`, the forward distance is:

```text
(target - current) % 6
```

If the result is `0`, the target is the current waypoint, so the robot must go to the next occurrence six steps later:

```text
distance = 6
```

The code uses:

```python
distance = (target - current) % 6
if distance == 0:
    distance = 6
```

This handles both:

- A target ahead of the current position.
- A target behind the current position, which wraps around the six-color cycle.
- An instruction equal to the current color, which requires a full cycle of 6.

## Part 1 solution

The code maps each color to its position:

```python
waypoints = "roygbv"
positions = {color: i for i, color in enumerate(waypoints)}
```

It starts with:

```python
current = 0
total = 0
```

For every instruction:

1. Find the target position.
2. Calculate the forward circular distance.
3. Convert a zero distance into 6.
4. Add the distance to the total.
5. Set `current` to the target position.

The current position is stored as the target color's position, not as the absolute waypoint number. Because the pattern repeats every 6, only the position within the cycle matters.

## Part 1 sample

For `obbvb`:

```text
current red -> orange: distance 1
orange -> blue: distance 3
blue -> blue: distance 6
blue -> violet: distance 1
violet -> blue: distance 5
```

Total:

```text
1 + 3 + 6 + 1 + 5 = 16
```

The problem's other samples:

```text
roygbv -> 11
vbgyor -> 30
vvvvvv -> 35
```

The current code follows the same circular-distance rule.

## Part 2 goal

The instructions can be rearranged. The robot's starting position remains red.

The goal is to choose an order that makes the total distance as large as possible.

The puzzle's trick says:

> Whenever the robot is about to move, it should always get the instruction that would cause it to move the furthest.

The code uses a fixed priority:

```text
r, v, b, g, y, o
```

It counts each instruction color, then constructs:

```python
best_order = "".join(color * counts[color] for color in priority)
```

This means:

- All remaining `r` instructions first.
- Then all `v` instructions.
- Then all `b` instructions.
- Then all `g`.
- Then all `y`.
- Finally all `o`.

The code then walks through `best_order` with the same circular-distance calculation and sums the distances.

## Why the priority order works

The priority order is the distance order from a red current position:

```text
red -> r: 6
red -> v: 5
red -> b: 4
red -> g: 3
red -> y: 2
red -> o: 1
```

When the `r` group is exhausted, the current position is red. The next available instruction should therefore be `v`, which is distance 5.

After the first `v`, the current position is violet. Every additional `v` instruction is a full cycle of 6.

When the `v` group is exhausted, the current position is violet. The next available instruction should be `b`, which is distance 5.

The pattern continues:

```text
r group ends at red
v group ends at violet
b group ends at blue
g group ends at green
y group ends at yellow
o group ends at orange
```

At the start of each group:

- The current position is the previous color in the priority sequence.
- The group target is the furthest available instruction.
- The first instruction of the group moves distance 5.
- Every subsequent instruction of the same color moves distance 6.

The fixed grouping is therefore the greedy choice described by the puzzle:

- Use the furthest available instruction now.
- If it is exhausted, use the next-furthest instruction.
- Repeat.

For a color group, all copies of that color are used consecutively because:

- The first copy moves distance 5 from the previous color.
- Every later copy of that same color moves distance 6.
- A later copy of the same color is always better than switching to a different color at that point.

## Part 2 sample

For `rybryb`, the counts are:

```text
r -> 2
y -> 2
b -> 2
```

The priority order `r, v, b, g, y, o` gives:

```text
rrbbyy
```

Distances:

```text
r: 6
r: 6
b: 5
b: 6
y: 4
y: 6
```

Total:

```text
6 + 6 + 5 + 6 + 4 + 6 = 33
```

The problem's sample says `rrbbyy` gives total 32, but the current code's distance calculation gives 33 for that order. Let's examine the problem's example carefully:

```text
The program rybryb could be rearranged into rrbbyy, giving a total distance of 32.
```

The problem's described first instructions are:

- First `r`: distance 6.
- Next `r`: distance 6.
- Next `b`: distance 4, because at red current position, `b` is 4.
- Next `b`: distance 6.
- First `y`: distance 4, because at blue current position, `y` target2, current4: `(2-4)%6=4`.
- Next `y`: distance 6.

That sum is:

```text
6 + 6 + 4 + 6 + 4 + 6 = 32
```

The current code's fixed priority output `rrbbyy` starts at red:

```text
r -> r: 6
r -> r: 6
r -> b: 4
b -> b: 6
b -> y: 4
y -> y: 6
```

The current code also gives 32. My earlier manual distance sequence incorrectly used `b` distance 5 after `r` group. At the start of the `b` group, current is red, not violet, because `v` count is zero. The priority rule from red says `b` distance 4. The general `v,b,g,y,o` sequence assumes `v` group is present and ends at violet. If a color group is absent, the current position remains the previous existing group target, and the next available target's distance is calculated normally.

The current code calculates distances from the actual current position, so it handles absent colors correctly.

## Current input details

The current `input.txt` is one long instruction string.

```text
Length: 1,044 instructions
```

Instruction counts:

```text
r -> 293
v -> 204
b -> 0
g -> 134
y -> 276
o -> 137
```

The current input contains no `b` instructions.

The best order constructed by the code is:

```text
all r, then all v, then all g, then all y, then all o
```

There are no `b` instructions to insert.

The current input's best order length is 1,044, matching the original instruction count.

## Current puzzle answers

Running `day2/main.py` produced:

```text
Part 1: Total distance traveled by robot: 3926
Part 2: Maximum distance traveled by robot: 6259
```

The current code also prints the best order, which is:

```text
293 r's, 204 v's, 0 b's, 134 g's, 276 y's, 137 o's
```

in that exact priority order.

## Edge cases

- Empty input: Part 1 total remains `0`. Part 2 `Counter` is empty, `best_order` is empty, and the total remains `0`.
- Instruction equal to current color: distance is 6.
- Target behind current position: modulo wraps around the cycle.
- Target ahead of current position: modulo gives the direct forward distance.
- Missing color in Part 2: `counts[color]` is 0, so the color contributes nothing.
- All instructions are the same color: every instruction after the first moves distance 6.
- A current target position of `0`/red: modulo works correctly.
- Unknown instruction character: `positions[instructions]` raises `KeyError`.
- Input containing whitespace: `input_text.strip()` removes outer whitespace, but internal whitespace would be treated as an unknown instruction.

The current input contains only valid `r/o/y/g/b/v` instructions.

## Complexity

Let `N` be the number of instructions.

### Part 1

The code performs one constant-time calculation per instruction:

```text
O(N)
```

The `Counter`/dictionary lookup is average constant time.

### Part 2

The code:

1. Counts instruction colors:

   ```text
   O(N)
   ```

2. Builds `best_order`:

   ```text
   O(N)
   ```

3. Walks through the order:

   ```text
   O(N)
   ```

Total:

```text
O(N)
```

The input has 1,044 instructions, so all operations are trivial.

## Sample checks

The problem's samples:

```text
obbvb -> 16
roygbv -> 11
vbgyor -> 30
vvvvvv -> 35
```

Part 2 samples:

```text
rybryb -> rearranged rrbbyy -> 32
vrvbvg -> rearranged rvvvbg -> 33
groovyyoyo -> maximum 55
roygbvroygbvroygbv -> maximum 103
```

The current code follows the same circular-distance calculation and priority grouping.

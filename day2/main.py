if __name__ == "__main__":
    from pathlib import Path

    input_path = Path(__file__).parent / "input.txt"
    input_text = input_path.read_text().strip()

    # Part 1: Starting at a red waypoint, get the total distance traveled by robot in the circular pattern of roygbv sequence.
    waypoints = "roygbv"
    positions = {color: i for i, color in enumerate(waypoints)}

    current = 0
    total = 0

    for instructions in input_text:
        target = positions[instructions]
        distance = (target - current) % 6
        if distance == 0:
            distance = 6

        total += distance
        current = target

    print(f"Part 1: Total distance traveled by robot: {total}")

    # Part 2: Rearrange the instructions to maximize the total distance traveled by robot in the circular pattern of roygbv sequence.
    # r is priority, followed by v, b, g, y, o
    from itertools import permutations
    from collections import Counter

    counts = Counter(input_text)
    priority = "rvbgyo"

    best_order = "".join(color * counts[color] for color in priority)

    current = 0
    max_distance = 0

    for color in best_order:
        target = positions[color]
        max_distance += (target - current) % 6 or 6
        current = target

    print(f"Part 2: Maximum distance traveled by robot: {max_distance}")
    print(f"Part 2: Best order of instructions: {best_order}")

from pathlib import Path

if __name__ == "__main__":
    input_path = Path(__file__).resolve().parent / "input.txt"
    input_text = list(map(int, input_path.read_text().splitlines()))

    # Part 1: Identify the three most common IDs in the list, and return the product of those three IDs.
    from collections import Counter

    counter = Counter(input_text)
    most_common_ids = counter.most_common(3)
    product_of_most_common_ids = (
        most_common_ids[0][0] * most_common_ids[1][0] * most_common_ids[2][0]
    )
    print(f"Part 1: Product of the three most common IDs: {product_of_most_common_ids}")

    # Part 2: Identify the three least common IDs in the list, and return the product of those three IDs.
    least_common_ids = counter.most_common()[:-4:-1]
    product_of_least_common_ids = (
        least_common_ids[0][0] * least_common_ids[1][0] * least_common_ids[2][0]
    )
    print(
        f"Part 2: Product of the three least common IDs: {product_of_least_common_ids}"
    )

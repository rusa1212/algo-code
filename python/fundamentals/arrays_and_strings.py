def build_prefix_sums(values):
    """Build cumulative sums: O(n) time and O(n) extra space."""
    prefix_sums = [0]
    for value in values:
        prefix_sums.append(prefix_sums[-1] + value)
    return prefix_sums


def sum_subarray(prefix_sums, start, end):
    """Sum values from start to end (inclusive) in O(1) time."""
    if start < 0 or end < start or end >= len(prefix_sums) - 1:
        raise ValueError("start and end must identify a valid non-empty range")
    return prefix_sums[end + 1] - prefix_sums[start]


def character_frequencies(text):
    """Count each character in one pass: O(n) time and O(k) extra space."""
    frequencies = {}
    for character in text:
        frequencies[character] = frequencies.get(character, 0) + 1
    return frequencies


def main():
    numbers = [2, 4, 1, 7, 3]
    prefix_sums = build_prefix_sums(numbers)
    print("array:", numbers)
    print("prefix sums:", prefix_sums)
    print("sum of indexes 1 through 3:", sum_subarray(prefix_sums, 1, 3))

    text = "algorithm"
    print("text:", text)
    print("character frequencies:", character_frequencies(text))


if __name__ == "__main__":
    main()

def first_value(values):
    """Return the first value: O(1) time and O(1) extra space."""
    if not values:
        return None
    return values[0]


def sum_values(values):
    """Sum all values: O(n) time and O(1) extra space."""
    total = 0
    for value in values:
        total += value
    return total


def doubled_values(values):
    """Build a doubled list: O(n) time and O(n) extra space."""
    result = []
    for value in values:
        result.append(value * 2)
    return result


def has_duplicate(values):
    """Check every pair: O(n^2) time and O(1) extra space."""
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            if values[i] == values[j]:
                return True
    return False


def main():
    numbers = [3, 1, 4, 1, 5]
    print("first value:", first_value(numbers))
    print("sum:", sum_values(numbers))
    print("doubled values:", doubled_values(numbers))
    print("has duplicate:", has_duplicate(numbers))


if __name__ == "__main__":
    main()

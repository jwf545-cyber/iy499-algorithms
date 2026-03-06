def sum_to_n(n: int) -> int:
    """
    Return the sum of all integers from 1 to n.
    Example: sum_to_n(5) returns 15.
    """
    total = 0

    for i in range(1, n + 1):
        total += i

    return total


def count_positives(data: list[int]) -> int:
    """
    Count how many numbers in the list are greater than 0.
    Example: count_positives([-2, -1, 0, 1, 2]) returns 2.
    """
    count = 0

    for number in data:
        if number > 0:
            count += 1

    return count


def max_value(data: list[int]) -> int:
    """
    Return the largest value in the list.
    Example: max_value([3, 7, 2, 9, 1]) returns 9.
    """
    maximum = data[0]

    for number in data:
        if number > maximum:
            maximum = number

    return maximum
def total(marks: list[int]) -> int:
    """Return the sum of the marks, using recursion."""
    if not marks:
        return 0
    return marks[0] + total(marks[1:])


print(total([78, 65, 55]))
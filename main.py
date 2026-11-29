# A basic bubble sort function.
def bubble_sort(arr):
    """Sort a list in place and return the same list object."""

    n = len(arr)

    for i in range(n - 1):
        swapped = False

        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


# A generator expression avoids creating a separate list of squared values.
def sum_of_squares(numbers):
    """Return the sum of the squares of the supplied numbers."""

    return sum(number ** 2 for number in numbers)

